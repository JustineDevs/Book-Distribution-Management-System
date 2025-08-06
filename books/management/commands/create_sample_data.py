from django.core.management.base import BaseCommand
from books.models import BookCategory, Book
from datetime import date
from decimal import Decimal
from django.db import models


class Command(BaseCommand):
    help = 'Create sample book categories and books for demonstration'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create categories
        categories_data = [
            {
                'name': 'Business Analytics',
                'description': 'Books focused on business intelligence, data analysis, and analytics techniques'
            },
            {
                'name': 'Python Programming',
                'description': 'Python programming books for beginners to advanced developers'
            },
            {
                'name': 'Data Science',
                'description': 'Comprehensive data science and machine learning resources'
            },
            {
                'name': 'Mathematics',
                'description': 'Mathematical concepts and applications in technology'
            },
            {
                'name': 'Web Development',
                'description': 'Frontend and backend web development technologies'
            }
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = BookCategory.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create sample books
        books_data = [
            {
                'title': 'Python for Data Analysis',
                'subtitle': 'Data Wrangling with Pandas, NumPy, and IPython',
                'author': 'Wes McKinney',
                'publisher': 'O\'Reilly Media',
                'publish_date': date(2017, 10, 1),
                'category': 'Python Programming',
                'distribution_expenses': Decimal('1250.50')
            },
            {
                'title': 'Business Intelligence',
                'subtitle': 'The Savvy Manager\'s Guide',
                'author': 'David Loshin',
                'publisher': 'Morgan Kaufmann',
                'publish_date': date(2012, 8, 1),
                'category': 'Business Analytics',
                'distribution_expenses': Decimal('980.75')
            },
            {
                'title': 'Introduction to Machine Learning',
                'subtitle': 'A Guide for Data Scientists',
                'author': 'Andreas C. Müller',
                'publisher': 'MIT Press',
                'publish_date': date(2016, 9, 1),
                'category': 'Data Science',
                'distribution_expenses': Decimal('1450.25')
            },
            {
                'title': 'Linear Algebra Done Right',
                'subtitle': 'Third Edition',
                'author': 'Sheldon Axler',
                'publisher': 'Springer',
                'publish_date': date(2015, 7, 1),
                'category': 'Mathematics',
                'distribution_expenses': Decimal('875.00')
            },
            {
                'title': 'Django for Beginners',
                'subtitle': 'Build websites with Python and Django',
                'author': 'William S. Vincent',
                'publisher': 'Leanpub',
                'publish_date': date(2018, 3, 1),
                'category': 'Web Development',
                'distribution_expenses': Decimal('650.30')
            },
            {
                'title': 'Advanced Analytics with Spark',
                'subtitle': 'Patterns for Learning from Data at Scale',
                'author': 'Sandy Ryza',
                'publisher': 'O\'Reilly Media',
                'publish_date': date(2017, 6, 1),
                'category': 'Data Science',
                'distribution_expenses': Decimal('1100.80')
            },
            {
                'title': 'Business Analytics',
                'subtitle': 'Methods, Models, and Decisions',
                'author': 'James R. Evans',
                'publisher': 'Pearson',
                'publish_date': date(2016, 1, 1),
                'category': 'Business Analytics',
                'distribution_expenses': Decimal('920.45')
            },
            {
                'title': 'Fluent Python',
                'subtitle': 'Clear, Concise, and Effective Programming',
                'author': 'Luciano Ramalho',
                'publisher': 'O\'Reilly Media',
                'publish_date': date(2015, 8, 1),
                'category': 'Python Programming',
                'distribution_expenses': Decimal('1050.60')
            },
            {
                'title': 'Calculus: Early Transcendentals',
                'subtitle': 'Eighth Edition',
                'author': 'James Stewart',
                'publisher': 'Cengage Learning',
                'publish_date': date(2015, 1, 1),
                'category': 'Mathematics',
                'distribution_expenses': Decimal('750.90')
            },
            {
                'title': 'React: Up & Running',
                'subtitle': 'Building Web Applications',
                'author': 'Stoyan Stefanov',
                'publisher': 'O\'Reilly Media',
                'publish_date': date(2016, 5, 1),
                'category': 'Web Development',
                'distribution_expenses': Decimal('890.25')
            },
            {
                'title': 'Data Science from Scratch',
                'subtitle': 'First Principles with Python',
                'author': 'Joel Grus',
                'publisher': 'O\'Reilly Media',
                'publish_date': date(2015, 4, 1),
                'category': 'Data Science',
                'distribution_expenses': Decimal('780.40')
            },
            {
                'title': 'Python Crash Course',
                'subtitle': 'A Hands-On, Project-Based Introduction to Programming',
                'author': 'Eric Matthes',
                'publisher': 'No Starch Press',
                'publish_date': date(2019, 5, 1),
                'category': 'Python Programming',
                'distribution_expenses': Decimal('720.15')
            },
            {
                'title': 'Business Statistics',
                'subtitle': 'A Decision-Making Approach',
                'author': 'David F. Groebner',
                'publisher': 'Pearson',
                'publish_date': date(2017, 2, 1),
                'category': 'Business Analytics',
                'distribution_expenses': Decimal('850.70')
            },
            {
                'title': 'Discrete Mathematics',
                'subtitle': 'An Open Introduction',
                'author': 'Oscar Levin',
                'publisher': 'Open Textbook Library',
                'publish_date': date(2018, 8, 1),
                'category': 'Mathematics',
                'distribution_expenses': Decimal('450.00')
            }
        ]

        books_created = 0
        for book_data in books_data:
            book, created = Book.objects.get_or_create(
                title=book_data['title'],
                author=book_data['author'],
                defaults={
                    'subtitle': book_data['subtitle'],
                    'publisher': book_data['publisher'],
                    'publish_date': book_data['publish_date'],
                    'category': categories[book_data['category']],
                    'distribution_expenses': book_data['distribution_expenses']
                }
            )
            if created:
                books_created += 1
                self.stdout.write(f'Created book: {book.title}')

        self.stdout.write(
            self.style.SUCCESS(
                f'\nSample data created successfully!\n'
                f'Categories: {len(categories)}\n'
                f'Books: {books_created}\n'
                f'Total Expenses: ${Book.objects.aggregate(total=models.Sum("distribution_expenses"))["total"] or 0:.2f}'
            )
        ) 