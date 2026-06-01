from decimal import Decimal
from django.conf import settings
from library.models import Book

class Cart:
    """Класс для управления корзиной покупателя"""
    
    def __init__(self, request):
        """Инициализация корзины из сессии"""
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart
    
    def add(self, book, quantity=1, reload=False):
        book_id = str(book.id)
        if book_id not in self.cart:
            self.cart[book_id] = {'quantity': 0, 'price': str(book.price)}
        
        if reload:
            self.cart[book_id]['quantity'] = quantity
        else:
            self.cart[book_id]['quantity'] += quantity
        
        self.save()
    
    def save(self):
        """Сохранение корзины в сессию"""
        self.session[settings.CART_SESSION_ID] = self.cart
        self.session.modified = True
    
    def remove(self, book):
        """Удаление товара из корзины"""
        book_id = str(book.id)
        if book_id in self.cart:
            del self.cart[book_id]
            self.save()
    
    def __iter__(self):
        """Перебор элементов корзины"""
        book_ids = self.cart.keys()
        books = Book.objects.filter(id__in=book_ids)
        for book in books:
            self.cart[str(book.id)]['book'] = book
        
        for item in self.cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item
    
    def __len__(self):
        """Общее количество товаров в корзине"""
        return sum(item['quantity'] for item in self.cart.values())
    
    def get_total_price(self):
        """Общая стоимость корзины"""
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())
    
    def clear(self):
        """Очистка корзины"""
        del self.session[settings.CART_SESSION_ID]
        self.session.modified = True