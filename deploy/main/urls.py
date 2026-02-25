from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('injectors/', views.injectors_list, name='injectors'),
    path('injectors/<int:pk>/', views.injector_detail, name='injector_detail'),
    path('injectors/<int:pk>/buy/', views.buy_injector, name='buy_injector'),
    path('services/', views.services_list, name='services'),
    path('services/<int:pk>/book/', views.book_service, name='book_service'),
    path('my/orders/', views.my_orders, name='my_orders'),
    path('my/appointments/', views.my_appointments, name='my_appointments'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
