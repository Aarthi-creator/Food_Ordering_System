from django.shortcuts import render, redirect
from .models import Order, OrderItem
from restaurants.models import MenuItem

def place_order(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('view_cart')

    order = Order.objects.create(user=request.user)

    for item_id, quantity in cart.items():
        item = MenuItem.objects.get(id=item_id)

        OrderItem.objects.create(
            order=order,
            item_name=item.name,
            price=item.price,
            quantity=quantity
        )

    request.session['cart'] = {}

    return render(request, 'orders/order_success.html', {'order': order})
