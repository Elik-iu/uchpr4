from django import forms
from library.models import Order

class CartAddProductForm(forms.Form):
    """Форма для добавления товара в корзину"""
    quantity = forms.IntegerField(min_value=1, max_value=99, initial=1, label="Количество")
    reload = forms.BooleanField(required=False, initial=False, widget=forms.HiddenInput)


class OrderCreateForm(forms.ModelForm):
    """Форма для оформления заказа"""
    class Meta:
        model = Order
        fields = ['delivery_method', 'delivery_address', 'comment']
        widgets = {
            'delivery_address': forms.Textarea(attrs={'rows': 3}),
            'comment': forms.Textarea(attrs={'rows': 2}),
        }
        labels = {
            'delivery_method': 'Способ доставки',
            'delivery_address': 'Адрес доставки',
            'comment': 'Комментарий к заказу',
        }