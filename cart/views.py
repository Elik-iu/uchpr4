from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from library.models import Book, Order, OrderItem
from .cart import Cart
from .forms import CartAddProductForm, OrderCreateForm

@require_POST
def cart_add(request, book_id):
    """Добавление книги в корзину"""
    cart = Cart(request)
    book = get_object_or_404(Book, id=book_id, is_available=True)
    form = CartAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(book=book, quantity=cd['quantity'], reload=cd['reload'])
    return redirect('cart:cart_detail')  # ← ИСПРАВЛЕНО


def cart_remove(request, book_id):
    """Удаление книги из корзины"""
    cart = Cart(request)
    book = get_object_or_404(Book, id=book_id)
    cart.remove(book)
    return redirect('cart:cart_detail')  # ← ИСПРАВЛЕНО


def cart_detail(request):
    """Просмотр корзины"""
    cart = Cart(request)
    return render(request, 'cart/cart_detail.html', {'cart': cart})


@login_required
def order_create(request):
    """Оформление заказа"""
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, 'Ваша корзина пуста. Добавьте книги для оформления заказа.')
        return redirect('book_list')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_price = cart.get_total_price()
            order.save()
            
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    book=item['book'],
                    quantity=item['quantity'],
                    price=item['price']
                )
            
            cart.clear()
            messages.success(request, f'Заказ #{order.id} успешно оформлен!')
            return redirect('cart:order_detail', order_id=order.id)  # ← ИСПРАВЛЕНО
    else:
        form = OrderCreateForm()
    
    return render(request, 'cart/order_create.html', {
        'cart': cart,
        'form': form,
    })


@login_required
def order_detail(request, order_id):
    """Детальная страница заказа"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'cart/order_detail.html', {'order': order})


@login_required
def order_list(request):
    """Список заказов пользователя"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'cart/order_list.html', {'orders': orders})