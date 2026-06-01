from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Book, Author, Category, Publisher, Reader, BorrowRecord, Review
from .forms import (BookForm, AuthorForm, CategoryForm, PublisherForm, 
                    ReaderForm, BorrowRecordForm, ReviewForm, RegisterForm, LoginForm)
from cart.forms import CartAddProductForm


# -------------------- Главная страница --------------------
def index(request):
    books = Book.objects.filter(is_available=True)[:6]
    return render(request, 'library/index.html', {'books': books})


# -------------------- CRUD для Book (с проверкой прав) --------------------
class BookListView(ListView):
    model = Book
    template_name = 'library/book_list.html'
    context_object_name = 'books'


class BookDetailView(DetailView):
    model = Book
    template_name = 'library/book_detail.html'
    context_object_name = 'book'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CartAddProductForm()
        return context


class BookCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'library/book_form.html'
    success_url = reverse_lazy('book_list')
    permission_required = 'library.add_book'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для добавления книг.')
        return redirect('book_list')


class BookUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'library/book_form.html'
    success_url = reverse_lazy('book_list')
    permission_required = 'library.change_book'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для редактирования книг.')
        return redirect('book_list')


class BookDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Book
    template_name = 'library/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')
    permission_required = 'library.delete_book'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для удаления книг.')
        return redirect('book_list')


# -------------------- CRUD для Author (с проверкой прав) --------------------
class AuthorListView(ListView):
    model = Author
    template_name = 'library/author_list.html'
    context_object_name = 'authors'


class AuthorDetailView(DetailView):
    model = Author
    template_name = 'library/author_detail.html'
    context_object_name = 'author'


class AuthorCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Author
    form_class = AuthorForm
    template_name = 'library/author_form.html'
    success_url = reverse_lazy('author_list')
    permission_required = 'library.add_author'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для добавления авторов.')
        return redirect('author_list')


class AuthorUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = 'library/author_form.html'
    success_url = reverse_lazy('author_list')
    permission_required = 'library.change_author'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для редактирования авторов.')
        return redirect('author_list')


class AuthorDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Author
    template_name = 'library/author_confirm_delete.html'
    success_url = reverse_lazy('author_list')
    permission_required = 'library.delete_author'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для удаления авторов.')
        return redirect('author_list')


# -------------------- CRUD для Category (с проверкой прав) --------------------
class CategoryListView(ListView):
    model = Category
    template_name = 'library/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'library/category_detail.html'
    context_object_name = 'category'


class CategoryCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'library/category_form.html'
    success_url = reverse_lazy('category_list')
    permission_required = 'library.add_category'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для добавления категорий.')
        return redirect('category_list')


class CategoryUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'library/category_form.html'
    success_url = reverse_lazy('category_list')
    permission_required = 'library.change_category'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для редактирования категорий.')
        return redirect('category_list')


class CategoryDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Category
    template_name = 'library/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')
    permission_required = 'library.delete_category'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для удаления категорий.')
        return redirect('category_list')


# -------------------- CRUD для Publisher (с проверкой прав) --------------------
class PublisherListView(ListView):
    model = Publisher
    template_name = 'library/publisher_list.html'
    context_object_name = 'publishers'


class PublisherDetailView(DetailView):
    model = Publisher
    template_name = 'library/publisher_detail.html'
    context_object_name = 'publisher'


class PublisherCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Publisher
    form_class = PublisherForm
    template_name = 'library/publisher_form.html'
    success_url = reverse_lazy('publisher_list')
    permission_required = 'library.add_publisher'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для добавления издательств.')
        return redirect('publisher_list')


class PublisherUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Publisher
    form_class = PublisherForm
    template_name = 'library/publisher_form.html'
    success_url = reverse_lazy('publisher_list')
    permission_required = 'library.change_publisher'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для редактирования издательств.')
        return redirect('publisher_list')


class PublisherDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Publisher
    template_name = 'library/publisher_confirm_delete.html'
    success_url = reverse_lazy('publisher_list')
    permission_required = 'library.delete_publisher'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для удаления издательств.')
        return redirect('publisher_list')


# -------------------- CRUD для Reader (с проверкой прав) --------------------
class ReaderListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Reader
    template_name = 'library/reader_list.html'
    context_object_name = 'readers'
    permission_required = 'library.view_reader'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для просмотра списка читателей.')
        return redirect('index')


class ReaderDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Reader
    template_name = 'library/reader_detail.html'
    context_object_name = 'reader'
    permission_required = 'library.view_reader'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для просмотра информации о читателе.')
        return redirect('index')


class ReaderCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Reader
    form_class = ReaderForm
    template_name = 'library/reader_form.html'
    success_url = reverse_lazy('reader_list')
    permission_required = 'library.add_reader'

    def form_valid(self, form):
        # Автоматически связываем читателя с текущим пользователем
        form.instance.user = self.request.user
        return super().form_valid(form)
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для добавления читателей.')
        return redirect('reader_list')


class ReaderUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Reader
    form_class = ReaderForm
    template_name = 'library/reader_form.html'
    success_url = reverse_lazy('reader_list')
    permission_required = 'library.change_reader'
    
    def form_valid(self, form):
        # Автоматически связываем читателя с текущим пользователем
        form.instance.user = self.request.user
        return super().form_valid(form)
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для редактирования читателей.')
        return redirect('reader_list')


class ReaderDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Reader
    template_name = 'library/reader_confirm_delete.html'
    success_url = reverse_lazy('reader_list')
    permission_required = 'library.delete_reader'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для удаления читателей.')
        return redirect('reader_list')


# -------------------- CRUD для BorrowRecord (с проверкой прав) --------------------
class BorrowRecordListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = BorrowRecord
    template_name = 'library/borrow_list.html'
    context_object_name = 'borrows'
    permission_required = 'library.view_borrowrecord'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для просмотра выдач.')
        return redirect('index')


class BorrowRecordDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = BorrowRecord
    template_name = 'library/borrow_detail.html'
    context_object_name = 'borrow'
    permission_required = 'library.view_borrowrecord'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для просмотра информации о выдаче.')
        return redirect('index')


class BorrowRecordCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = BorrowRecord
    form_class = BorrowRecordForm
    template_name = 'library/borrow_form.html'
    success_url = reverse_lazy('borrow_list')
    permission_required = 'library.add_borrowrecord'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для добавления записей о выдаче.')
        return redirect('borrow_list')


class BorrowRecordUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = BorrowRecord
    form_class = BorrowRecordForm
    template_name = 'library/borrow_form.html'
    success_url = reverse_lazy('borrow_list')
    permission_required = 'library.change_borrowrecord'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для редактирования выдач.')
        return redirect('borrow_list')


class BorrowRecordDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = BorrowRecord
    template_name = 'library/borrow_confirm_delete.html'
    success_url = reverse_lazy('borrow_list')
    permission_required = 'library.delete_borrowrecord'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для удаления записей о выдаче.')
        return redirect('borrow_list')


# -------------------- CRUD для Review (с проверкой прав) --------------------
class ReviewListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Review
    template_name = 'library/review_list.html'
    context_object_name = 'reviews'
    permission_required = 'library.view_review'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для просмотра отзывов.')
        return redirect('index')


class ReviewDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Review
    template_name = 'library/review_detail.html'
    context_object_name = 'review'
    permission_required = 'library.view_review'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для просмотра отзыва.')
        return redirect('index')


class ReviewCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'library/review_form.html'
    success_url = reverse_lazy('review_list')
    permission_required = 'library.add_review'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для добавления отзывов.')
        return redirect('review_list')


class ReviewUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'library/review_form.html'
    success_url = reverse_lazy('review_list')
    permission_required = 'library.change_review'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для редактирования отзывов.')
        return redirect('review_list')


class ReviewDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Review
    template_name = 'library/review_confirm_delete.html'
    success_url = reverse_lazy('review_list')
    permission_required = 'library.delete_review'
    
    def handle_no_permission(self):
        messages.error(self.request, 'У вас нет прав для удаления отзывов.')
        return redirect('review_list')


# -------------------- Авторизация и регистрация --------------------
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Автоматически создаём читателя для нового пользователя
            Reader.objects.get_or_create(user=user, defaults={'is_active': True})
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('index')
        else:
            messages.error(request, 'Ошибка регистрации. Проверьте введённые данные.')
    else:
        form = RegisterForm()
    return render(request, 'library/register.html', {'form': form})


def user_login(request):
    """Авторизация пользователя"""
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}!')
            return redirect('index')
    else:
        form = LoginForm()
    return render(request, 'library/login.html', {'form': form})


@login_required
def user_logout(request):
    """Выход пользователя"""
    logout(request)
    messages.info(request, 'Вы вышли из системы.')
    return redirect('index')