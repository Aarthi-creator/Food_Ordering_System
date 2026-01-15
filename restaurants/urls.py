from django.urls import path
from .views import restaurant_list
from .views import home, restaurant_detail

urlpatterns = [
    path('', home, name='home'),
    path('<int:restaurant_id>/', restaurant_detail, name='restaurant_detail')
    
]
