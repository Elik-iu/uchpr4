from django.urls import path
from . import views
from . import views

urlpatterns = [
    # Главная
    path('', views.index, name='index'),
    
    # ========== CRUD для книг ==========
    path('books/', views.BookListView.as_view(), name='book_list'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('books/create/', views.BookCreateView.as_view(), name='book_create'),
    path('books/<int:pk>/update/', views.BookUpdateView.as_view(), name='book_update'),
    path('books/<int:pk>/delete/', views.BookDeleteView.as_view(), name='book_delete'),
    
    # ========== CRUD для авторов ==========
    path('authors/', views.AuthorListView.as_view(), name='author_list'),
    path('authors/<int:pk>/', views.AuthorDetailView.as_view(), name='author_detail'),
    path('authors/create/', views.AuthorCreateView.as_view(), name='author_create'),
    path('authors/<int:pk>/update/', views.AuthorUpdateView.as_view(), name='author_update'),
    path('authors/<int:pk>/delete/', views.AuthorDeleteView.as_view(), name='author_delete'),
    
    # ========== CRUD для категорий ==========
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('categories/<int:pk>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('categories/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('categories/<int:pk>/update/', views.CategoryUpdateView.as_view(), name='category_update'),
    path('categories/<int:pk>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),
    
    # ========== CRUD для издательств ==========
    path('publishers/', views.PublisherListView.as_view(), name='publisher_list'),
    path('publishers/<int:pk>/', views.PublisherDetailView.as_view(), name='publisher_detail'),
    path('publishers/create/', views.PublisherCreateView.as_view(), name='publisher_create'),
    path('publishers/<int:pk>/update/', views.PublisherUpdateView.as_view(), name='publisher_update'),
    path('publishers/<int:pk>/delete/', views.PublisherDeleteView.as_view(), name='publisher_delete'),
    
    # ========== CRUD для читателей ==========
    path('readers/', views.ReaderListView.as_view(), name='reader_list'),
    path('readers/<int:pk>/', views.ReaderDetailView.as_view(), name='reader_detail'),
    path('readers/create/', views.ReaderCreateView.as_view(), name='reader_create'),
    path('readers/<int:pk>/update/', views.ReaderUpdateView.as_view(), name='reader_update'),
    path('readers/<int:pk>/delete/', views.ReaderDeleteView.as_view(), name='reader_delete'),
    
    # ========== CRUD для выдач ==========
    path('borrows/', views.BorrowRecordListView.as_view(), name='borrow_list'),
    path('borrows/<int:pk>/', views.BorrowRecordDetailView.as_view(), name='borrow_detail'),
    path('borrows/create/', views.BorrowRecordCreateView.as_view(), name='borrow_create'),
    path('borrows/<int:pk>/update/', views.BorrowRecordUpdateView.as_view(), name='borrow_update'),
    path('borrows/<int:pk>/delete/', views.BorrowRecordDeleteView.as_view(), name='borrow_delete'),
    
    # ========== CRUD для отзывов ==========
    path('reviews/', views.ReviewListView.as_view(), name='review_list'),
    path('reviews/<int:pk>/', views.ReviewDetailView.as_view(), name='review_detail'),
    path('reviews/create/', views.ReviewCreateView.as_view(), name='review_create'),
    path('reviews/<int:pk>/update/', views.ReviewUpdateView.as_view(), name='review_update'),
    path('reviews/<int:pk>/delete/', views.ReviewDeleteView.as_view(), name='review_delete'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]