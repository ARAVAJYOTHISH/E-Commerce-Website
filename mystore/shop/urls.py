from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'), 
    path('signup', views.signup, name='signup'),
    path('login', views.login, name='login'),
    path('cart', views.cart, name='cart'),
    path('add/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('inc/<int:id>/', views.increment, name='increment'),
    path('dec/<int:id>/', views.decrement, name='decrement'),
    path('remove/<int:id>/', views.remove, name='remove'),
    path('checkout/', views.checkout, name='checkout'),
    path('logout/', views.logout_view, name='logout'),
]