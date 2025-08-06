from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    # Home page
    path('', views.home, name='home'),

    # Example data page
    path('examples/', views.example_data, name='example_data'),

    # Book Category URLs
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/<int:pk>/update/', views.category_update, name='category_update'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),

    # Book URLs
    path('books/', views.book_list, name='book_list'),
    path('books/create/', views.book_create, name='book_create'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
    path('books/<int:pk>/update/', views.book_update, name='book_update'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),

    # Report URLs
    path('reports/', views.expense_report, name='expense_report'),
    path('api/chart-data/', views.api_chart_data, name='api_chart_data'),
] 