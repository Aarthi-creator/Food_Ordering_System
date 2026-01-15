from django.shortcuts import render, get_object_or_404
from .models import Restaurant, Category, MenuItem

# Create your views here.
def restaurant_list(request):
    restaurants = Restaurant.objects.filter(is_open=True)
    return render(request, 'restaurants/list.html', {'restaurants': restaurants})

def home(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'restaurants/home.html', {'restaurants': restaurants})

def restaurant_detail(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    categories = Category.objects.filter(restaurant=restaurant)
    menu_items = MenuItem.objects.filter(category__restaurant=restaurant)

    return render(
        request,
        'restaurants/restaurant_detail.html',
        {
            'restaurant': restaurant,
            'categories': categories,
            'menu_items': menu_items
        }
    )