from django.shortcuts import redirect
from django.shortcuts import render
from restaurants.models import MenuItem


def add_to_cart(request, item_id):
    cart = request.session.get('cart', {})
    cart[str(item_id)] = cart.get(str(item_id), 0) + 1
    request.session['cart'] = cart
    return redirect('home')

def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for item_id, quantity in cart.items():
        item = MenuItem.objects.get(id=item_id)
        item.total_price = item.price * quantity
        item.quantity = quantity
        items.append(item)
        total += item.total_price

    return render(request, 'cart/cart.html', {
        'items': items,
        'total': total
    })
