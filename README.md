# Rumi Press - Book Distribution Management System

A comprehensive Django-based web application for managing book distribution processes and tracking expenses for Rumi Press, one of the largest book distribution houses in the EdTech industry.

## Screenshots

### Dashboard Overview
![Dashboard](public/png_1.PNG)

### Add Book Form
![Add Book](public/png_2.PNG)

### Add Category Form  
![Add Category](public/png_3.PNG)

### Category Overview with Data
![Category Overview](public/png_4.PNG)

### Expense Reports & Analytics
![Expense Reports](public/png_5.png)

### Books Listing with Data
![Books Listing](public/png_6.png)

### Django Admin Interface
![Admin Interface](public/png_7.png)

### Example Data & Help Section
![Example Data](public/png_8.png)

## Features

### Core Functionality
- **Book Management**: Complete CRUD operations for books with detailed information
- **Category Management**: Organize books into categories (Business Analytics, Python, Data Science, Math, etc.)
- **Expense Tracking**: Track distribution expenses for each book
- **Advanced Reporting**: Interactive charts and analytics for expense analysis
- **Data Import**: Import existing data from Excel spreadsheets

### User Interface
- **Modern Design**: Responsive Bootstrap-based interface
- **Interactive Charts**: Chart.js powered visualizations
- **Search & Filter**: Advanced search and filtering capabilities
- **User-Friendly Forms**: Intuitive forms with validation and help text

### Security & Reliability
- **Admin Interface**: Full Django admin integration
- **Data Validation**: Comprehensive form validation
- **Error Handling**: User-friendly error messages and guidance
- **Data Integrity**: Proper foreign key relationships and constraints

## Project Structure

```
rumi_press/
├── books/                    # Main application
│   ├── models.py            # Database models
│   ├── views.py             # View logic
│   ├── forms.py             # Form definitions
│   ├── admin.py             # Admin interface
│   ├── urls.py              # URL routing
│   ├── management/          # Custom management commands
│   └── templates/           # HTML templates
├── rumi_press/              # Project settings
├── static/                  # Static files
├── manage.py               # Django management
└── README.md               # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**
   ```bash
   # If using git
   git clone <repository-url>
   cd Build-an-expense-tracker-app-in-Django
   ```

2. **Install dependencies**
   ```bash
   py -m pip install django openpyxl
   ```

3. **Run migrations**
   ```bash
   py manage.py makemigrations
   py manage.py migrate
   ```

4. **Create admin user**
   ```bash
   py manage.py createsuperuser
   # Or use the default admin account:
   # Username: admin
   # Password: admin123
   ```

5. **Start the development server**
   ```bash
   py manage.py runserver
   ```

6. **Access the application**
   - Main application: http://127.0.0.1:8000/
   - Admin interface: http://127.0.0.1:8000/admin/

## Usage Guide

### Getting Started

1. **Create Categories First**
   - Navigate to Categories → Add Category
   - Create categories like "Business Analytics", "Python", "Data Science", "Math"

2. **Add Books**
   - Go to Books → Add Book
   - Fill in all required fields including distribution expenses
   - Select appropriate category

3. **View Reports**
   - Access the Reports page to see expense analytics
   - Interactive charts show expenses by category

### Importing Data from Excel

If you have existing data in Excel format:

```bash
py manage.py import_books path/to/your/spreadsheet.xlsx
```

**Excel Format Requirements:**
- Sheet name: "Books" (or specify with --sheet option)
- Required columns: Title, Author, Publisher, Publish Date, Category, Distribution Expenses
- Date format: YYYY-MM-DD
- Expenses: Numeric values (can include $ and commas)

**Import Options:**
```bash
# Dry run (preview without importing)
py manage.py import_books spreadsheet.xlsx --dry-run

# Specify different sheet name
py manage.py import_books spreadsheet.xlsx --sheet "MyData"
```

### Admin Interface

Access the admin interface at `/admin/` to:
- Manage all books and categories
- View detailed information
- Bulk operations
- Advanced filtering and search

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`

## Features in Detail

### Book Management
- **Create**: Add new books with all required information
- **Read**: View book details with related information
- **Update**: Edit book information anytime
- **Delete**: Remove books with confirmation
- **Search**: Find books by title, author, or publisher
- **Filter**: Filter books by category

### Category Management
- **Organize**: Group books into logical categories
- **Track**: Monitor expenses per category
- **Analyze**: View category-wise statistics
- **Safety**: Prevent deletion of categories with books

### Expense Reporting
- **Visual Charts**: Interactive pie and bar charts
- **Category Analysis**: Detailed breakdown by category
- **Statistics**: Total expenses, book counts, averages
- **Export Ready**: Data ready for further analysis

### Data Import
- **Excel Support**: Import from .xlsx files
- **Flexible Format**: Handles various date and number formats
- **Error Handling**: Detailed error reporting
- **Validation**: Ensures data integrity during import

## Technical Details

### Models
- **BookCategory**: Categories for organizing books
- **Book**: Complete book information with expenses

### Key Features
- **Responsive Design**: Works on desktop and mobile
- **Modern UI**: Bootstrap 5 with custom styling
- **Interactive Charts**: Chart.js for data visualization
- **Form Validation**: Client and server-side validation
- **Error Handling**: User-friendly error messages
- **Search & Filter**: Advanced data exploration

### Security
- **CSRF Protection**: Built-in Django security
- **Admin Authentication**: Secure admin interface
- **Data Validation**: Comprehensive input validation
- **SQL Injection Protection**: Django ORM security

## Customization

### Adding New Fields
1. Modify models in `books/models.py`
2. Update forms in `books/forms.py`
3. Run migrations: `py manage.py makemigrations && py manage.py migrate`

### Styling
- CSS is in the base template
- Bootstrap classes for responsive design
- Custom gradients and colors for statistics cards

### Charts
- Chart.js configuration in expense report template
- Customizable colors and options
- Responsive chart sizing

## Troubleshooting

### Common Issues

1. **Import Errors**
   - Ensure Excel file has correct column headers
   - Check date format (YYYY-MM-DD)
   - Verify numeric values for expenses

2. **Chart Not Displaying**
   - Check browser console for JavaScript errors
   - Ensure Chart.js is loading properly
   - Verify data is being passed to template

3. **Database Issues**
   - Run migrations: `py manage.py migrate`
   - Check database file permissions
   - Verify model changes are applied

### Performance
- Database queries are optimized with select_related
- Pagination for large datasets
- Efficient chart data aggregation

## Contributing

This project is designed as a learning exercise for Django development. Key areas for improvement:

1. **Additional Features**
   - Export functionality
   - Advanced filtering
   - User authentication
   - API endpoints

2. **Enhancements**
   - More chart types
   - Data export options
   - Bulk operations
   - Advanced search

3. **Testing**
   - Unit tests
   - Integration tests
   - Performance testing

## License

This project is created for educational purposes as part of a Django development course.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django documentation
3. Examine the code comments for guidance

---

**Rumi Press Book Distribution Management System** - A comprehensive solution for tracking book distribution expenses and managing business processes efficiently. 