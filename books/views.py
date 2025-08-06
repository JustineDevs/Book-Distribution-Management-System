from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q
from django.http import JsonResponse
from .models import BookCategory, Book
from .forms import BookCategoryForm, BookForm

def home(request):
    """Home page with overview statistics"""
    total_books = Book.objects.count()
    total_categories = BookCategory.objects.count()
    total_expenses = Book.objects.aggregate(Sum('distribution_expenses'))['distribution_expenses__sum'] or 0
    
    # Get category-wise expenses for chart
    category_expenses = BookCategory.objects.annotate(
        total_expenses=Sum('books__distribution_expenses'),
        book_count=Count('books')
    ).order_by('-total_expenses')
    
    context = {
        'total_books': total_books,
        'total_categories': total_categories,
        'total_expenses': total_expenses,
        'category_expenses': category_expenses,
    }
    return render(request, 'books/home.html', context)

# Book Category CRUD Views
def category_list(request):
    """List all book categories"""
    categories = BookCategory.objects.annotate(
        total_expenses=Sum('books__distribution_expenses'),
        book_count=Count('books')
    ).all()
    
    # Calculate total books across all categories
    total_books = sum(category.book_count for category in categories)
    
    return render(request, 'books/category_list.html', {
        'categories': categories,
        'total_books': total_books
    })

def category_create(request):
    """Create a new book category"""
    if request.method == 'POST':
        form = BookCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book category created successfully!')
            return redirect('category_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookCategoryForm()
    
    return render(request, 'books/category_form.html', {'form': form, 'title': 'Add Book Category'})

def category_update(request, pk):
    """Update an existing book category"""
    category = get_object_or_404(BookCategory, pk=pk)
    if request.method == 'POST':
        form = BookCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book category updated successfully!')
            return redirect('category_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookCategoryForm(instance=category)
    
    return render(request, 'books/category_form.html', {
        'form': form, 
        'title': f'Edit {category.name}',
        'category': category
    })

def category_delete(request, pk):
    """Delete a book category"""
    category = get_object_or_404(BookCategory, pk=pk)
    
    # Calculate total expenses for this category
    total_expenses = category.books.aggregate(
        total=Sum('distribution_expenses')
    )['total'] or 0
    
    if request.method == 'POST':
        category.delete()
        messages.success(request, f'Book category "{category.name}" deleted successfully!')
        return redirect('category_list')
    
    return render(request, 'books/category_confirm_delete.html', {
        'category': category,
        'total_expenses': total_expenses
    })

# Book CRUD Views
def book_list(request):
    """List all books with filtering options"""
    books = Book.objects.select_related('category').all()
    
    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        books = books.filter(category_id=category_id)
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__icontains=search_query) |
            Q(publisher__icontains=search_query)
        )
    
    categories = BookCategory.objects.all()
    
    # Calculate total expenses
    total_expenses = sum(book.distribution_expenses for book in books)
    
    context = {
        'books': books,
        'categories': categories,
        'selected_category': category_id,
        'search_query': search_query,
        'total_expenses': total_expenses,
    }
    return render(request, 'books/book_list.html', context)

def book_create(request):
    """Create a new book"""
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('book_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookForm()
    
    return render(request, 'books/book_form.html', {'form': form, 'title': 'Add New Book'})

def book_detail(request, pk):
    """Show book details"""
    book = get_object_or_404(Book, pk=pk)
    
    # Calculate total expenses for the category
    category_total_expenses = book.category.books.aggregate(
        total=Sum('distribution_expenses')
    )['total'] or 0
    
    return render(request, 'books/book_detail.html', {
        'book': book,
        'category_total_expenses': category_total_expenses
    })

def book_update(request, pk):
    """Update an existing book"""
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookForm(instance=book)
    
    return render(request, 'books/book_form.html', {
        'form': form, 
        'title': f'Edit {book.title}',
        'book': book
    })

def book_delete(request, pk):
    """Delete a book"""
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        messages.success(request, f'Book "{book.title}" deleted successfully!')
        return redirect('book_list')
    
    return render(request, 'books/book_confirm_delete.html', {'book': book})

# Report Views
def expense_report(request):
    """Generate expense reports with charts"""
    # Get category-wise expenses
    category_expenses = BookCategory.objects.annotate(
        total_expenses=Sum('books__distribution_expenses'),
        book_count=Count('books')
    ).order_by('-total_expenses')
    
    # Get monthly expenses
    monthly_expenses = Book.objects.extra(
        select={'month': "strftime('%%Y-%%m', publish_date)"}
    ).values('month').annotate(
        total_expenses=Sum('distribution_expenses'),
        book_count=Count('id')
    ).order_by('month')
    
    # Calculate total expenses
    total_expenses = sum(float(cat.total_expenses or 0) for cat in category_expenses)
    
    # Calculate averages and percentages for each category
    for category in category_expenses:
        category.total_expenses = float(category.total_expenses or 0)
        if category.book_count > 0:
            category.average_expenses = category.total_expenses / category.book_count
        else:
            category.average_expenses = 0
        
        if total_expenses > 0:
            category.percentage = (category.total_expenses / total_expenses) * 100
        else:
            category.percentage = 0
    
    # Prepare data for charts
    chart_data = {
        'labels': [cat.name for cat in category_expenses],
        'expenses': [cat.total_expenses for cat in category_expenses],
        'book_counts': [cat.book_count for cat in category_expenses],
    }
    
    context = {
        'category_expenses': category_expenses,
        'monthly_expenses': monthly_expenses,
        'chart_data': chart_data,
        'total_expenses': total_expenses,
        'total_books': sum(chart_data['book_counts']),
    }
    return render(request, 'books/expense_report.html', context)

def api_chart_data(request):
    """API endpoint for chart data"""
    category_expenses = BookCategory.objects.annotate(
        total_expenses=Sum('books__distribution_expenses'),
        book_count=Count('books')
    ).order_by('-total_expenses')
    
    data = {
        'labels': [cat.name for cat in category_expenses],
        'expenses': [float(cat.total_expenses or 0) for cat in category_expenses],
        'book_counts': [cat.book_count for cat in category_expenses],
    }
    
    return JsonResponse(data)

def example_data(request):
    """Display example data for forms"""
    return render(request, 'books/example_data.html', {'title': 'Example Data'})
