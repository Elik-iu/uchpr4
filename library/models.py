from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    """Автор книги"""
    name = models.CharField(max_length=200, verbose_name="Имя автора")
    bio = models.TextField(blank=True, verbose_name="Биография")
    birth_date = models.DateField(null=True, blank=True, verbose_name="Дата рождения")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"


class Category(models.Model):
    """Категория книги"""
    name = models.CharField(max_length=100, verbose_name="Название категории")
    description = models.TextField(blank=True, verbose_name="Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Publisher(models.Model):
    """Издательство"""
    name = models.CharField(max_length=200, verbose_name="Название издательства")
    address = models.TextField(blank=True, verbose_name="Адрес")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    email = models.EmailField(blank=True, verbose_name="Email")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Издательство"
        verbose_name_plural = "Издательства"


class Book(models.Model):
    """Книга"""
    title = models.CharField(max_length=250, verbose_name="Название книги")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books', verbose_name="Автор")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='books', verbose_name="Категория")
    publisher = models.ForeignKey(Publisher, on_delete=models.SET_NULL, null=True, blank=True, related_name='books', verbose_name="Издательство")
    description = models.TextField(blank=True, verbose_name="Описание")
    published_year = models.IntegerField(null=True, blank=True, verbose_name="Год издания")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Цена")
    file = models.FileField(upload_to='books/', verbose_name="Файл книги (PDF/EPUB)")
    cover_image = models.ImageField(upload_to='covers/', null=True, blank=True, verbose_name="Обложка")
    is_available = models.BooleanField(default=True, verbose_name="Доступна для чтения")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"


class Reader(models.Model):
    """Читатель = пользователь сайта"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='reader', verbose_name="Пользователь")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    registered_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата регистрации")
    is_active = models.BooleanField(default=True, verbose_name="Активен")

    def __str__(self):
        return self.user.get_full_name() or self.user.username

    class Meta:
        verbose_name = "Читатель"
        verbose_name_plural = "Читатели"


class BorrowRecord(models.Model):
    """Запись о выдаче книги"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrows', verbose_name="Книга")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='borrows', verbose_name="Читатель")
    borrow_date = models.DateField(auto_now_add=True, verbose_name="Дата выдачи")
    return_date = models.DateField(null=True, blank=True, verbose_name="Дата возврата")
    due_date = models.DateField(verbose_name="Срок возврата")
    is_returned = models.BooleanField(default=False, verbose_name="Возвращена")

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"

    class Meta:
        verbose_name = "Запись о выдаче"
        verbose_name_plural = "Записи о выдаче"


class Review(models.Model):
    """Отзыв на книгу"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews', verbose_name="Книга")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews', verbose_name="Читатель")
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], verbose_name="Оценка (1-5)")
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата отзыва")

    def __str__(self):
        return f"{self.user.username} - {self.book.title} - {self.rating}★"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"


class Order(models.Model):
    """Заказ на покупку книг"""
    DELIVERY_CHOICES = [
        ('pickup', 'Самовывоз'),
        ('courier', 'Доставка курьером'),
        ('post', 'Почта России'),
    ]
    
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('processing', 'В обработке'),
        ('paid', 'Оплачен'),
        ('shipped', 'Отправлен'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменён'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name="Пользователь")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    delivery_method = models.CharField(max_length=20, choices=DELIVERY_CHOICES, default='pickup', verbose_name="Способ доставки")
    delivery_address = models.TextField(blank=True, verbose_name="Адрес доставки")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус заказа")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Общая сумма")
    comment = models.TextField(blank=True, verbose_name="Комментарий к заказу")

    def __str__(self):
        return f"Заказ #{self.id} - {self.user.username}"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"


class OrderItem(models.Model):
    """Позиция в заказе"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name="Заказ")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='order_items', verbose_name="Книга")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Количество")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за единицу")

    def __str__(self):
        return f"{self.book.title} x {self.quantity}"

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказов"