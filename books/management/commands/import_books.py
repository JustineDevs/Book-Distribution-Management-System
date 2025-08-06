from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from openpyxl import load_workbook
from books.models import BookCategory, Book
from decimal import Decimal
import os


class Command(BaseCommand):
    help = 'Import books from Excel spreadsheet'

    def add_arguments(self, parser):
        parser.add_argument(
            'file_path',
            type=str,
            help='Path to the Excel file'
        )
        parser.add_argument(
            '--sheet',
            type=str,
            default='Books',
            help='Sheet name to import from (default: Books)'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be imported without actually importing'
        )

    def handle(self, *args, **options):
        file_path = options['file_path']
        sheet_name = options['sheet']
        dry_run = options['dry_run']

        if not os.path.exists(file_path):
            raise CommandError(f'File not found: {file_path}')

        try:
            # Load the workbook
            workbook = load_workbook(file_path, read_only=True)
            
            if sheet_name not in workbook.sheetnames:
                raise CommandError(f'Sheet "{sheet_name}" not found. Available sheets: {workbook.sheetnames}')

            worksheet = workbook[sheet_name]
            
            # Find header row
            headers = []
            header_row = None
            
            for row_num, row in enumerate(worksheet.iter_rows(values_only=True), 1):
                if row and any(cell for cell in row if cell):
                    headers = [str(cell).strip() if cell else '' for cell in row]
                    header_row = row_num
                    break
            
            if not headers:
                raise CommandError('No headers found in the spreadsheet')

            self.stdout.write(f'Found headers: {headers}')
            
            # Map column names to indices
            column_map = {}
            required_columns = ['Title', 'Author', 'Publisher', 'Publish Date', 'Category', 'Distribution Expenses']
            
            for col_name in required_columns:
                try:
                    col_idx = headers.index(col_name)
                    column_map[col_name] = col_idx
                except ValueError:
                    self.stdout.write(self.style.WARNING(f'Warning: Column "{col_name}" not found'))
            
            if not column_map:
                raise CommandError('No required columns found in the spreadsheet')

            # Process data rows
            books_created = 0
            books_updated = 0
            categories_created = 0
            errors = []

            for row_num, row in enumerate(worksheet.iter_rows(min_row=header_row + 1, values_only=True), header_row + 1):
                if not any(cell for cell in row if cell):
                    continue  # Skip empty rows
                
                try:
                    # Extract data
                    title = str(row[column_map['Title']]).strip() if row[column_map['Title']] else None
                    author = str(row[column_map['Author']]).strip() if row[column_map['Author']] else None
                    publisher = str(row[column_map['Publisher']]).strip() if row[column_map['Publisher']] else None
                    category_name = str(row[column_map['Category']]).strip() if row[column_map['Category']] else None
                    
                    # Handle publish date
                    publish_date = row[column_map['Publish Date']]
                    if isinstance(publish_date, str):
                        from datetime import datetime
                        try:
                            publish_date = datetime.strptime(publish_date, '%Y-%m-%d').date()
                        except ValueError:
                            publish_date = None
                    elif hasattr(publish_date, 'date'):
                        publish_date = publish_date.date()
                    else:
                        publish_date = None
                    
                    # Handle distribution expenses
                    expenses = row[column_map['Distribution Expenses']]
                    if isinstance(expenses, (int, float)):
                        distribution_expenses = Decimal(str(expenses))
                    elif isinstance(expenses, str):
                        try:
                            distribution_expenses = Decimal(expenses.replace('$', '').replace(',', ''))
                        except:
                            distribution_expenses = Decimal('0.00')
                    else:
                        distribution_expenses = Decimal('0.00')

                    # Validate required fields
                    if not title or not author or not publisher or not category_name:
                        errors.append(f'Row {row_num}: Missing required fields')
                        continue

                    if not publish_date:
                        errors.append(f'Row {row_num}: Invalid publish date')
                        continue

                    if distribution_expenses <= 0:
                        errors.append(f'Row {row_num}: Invalid distribution expenses')
                        continue

                    if dry_run:
                        self.stdout.write(f'Would create: {title} by {author} ({category_name})')
                        books_created += 1
                        continue

                    # Create or get category
                    category, created = BookCategory.objects.get_or_create(
                        name=category_name,
                        defaults={'description': f'Imported category: {category_name}'}
                    )
                    if created:
                        categories_created += 1

                    # Create book
                    book, created = Book.objects.get_or_create(
                        title=title,
                        author=author,
                        category=category,
                        defaults={
                            'publisher': publisher,
                            'publish_date': publish_date,
                            'distribution_expenses': distribution_expenses,
                        }
                    )
                    
                    if created:
                        books_created += 1
                    else:
                        # Update existing book
                        book.publisher = publisher
                        book.publish_date = publish_date
                        book.distribution_expenses = distribution_expenses
                        book.save()
                        books_updated += 1

                except Exception as e:
                    errors.append(f'Row {row_num}: {str(e)}')

            # Summary
            self.stdout.write(self.style.SUCCESS(f'\nImport Summary:'))
            self.stdout.write(f'Categories created: {categories_created}')
            self.stdout.write(f'Books created: {books_created}')
            self.stdout.write(f'Books updated: {books_updated}')
            
            if errors:
                self.stdout.write(self.style.WARNING(f'\nErrors encountered:'))
                for error in errors[:10]:  # Show first 10 errors
                    self.stdout.write(f'  {error}')
                if len(errors) > 10:
                    self.stdout.write(f'  ... and {len(errors) - 10} more errors')

        except Exception as e:
            raise CommandError(f'Error processing file: {str(e)}')
        finally:
            workbook.close() 