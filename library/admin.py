from django.contrib import admin
from .models import Author, Category, Book, Publisher, Reader, BorrowRecord, Review, Order, OrderItem


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_date')
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'publisher', 'published_year', 'price', 'is_available')
    list_filter = ('author', 'category', 'is_available')
    search_fields = ('title', 'author__name')


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email')
    search_fields = ('name',)


@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'registered_date', 'is_active')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'phone')
    list_filter = ('is_active',)


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'user', 'borrow_date', 'due_date', 'is_returned')
    list_filter = ('is_returned',)
    search_fields = ('book__title', 'user__username')
    raw_id_fields = ('book', 'user')  # ← ДЛЯ УДОБНОГО ПОИСКА ПРИ ВЫБОРЕ
    autocomplete_fields = ('book', 'user')  # ← АВТОЗАПОЛНЕНИЕ
    list_editable = ('due_date', 'is_returned')  # ← РЕДАКТИРОВАНИЕ ПРЯМО В СПИСКЕ


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('book__title', 'user__username')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'status', 'total_price')
    list_filter = ('status', 'delivery_method')
    search_fields = ('user__username', 'user__email')


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'book', 'quantity', 'price')
    search_fields = ('book__title',)