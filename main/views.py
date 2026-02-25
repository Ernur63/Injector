from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from .models import Injector, ServiceType, Order, Appointment
from .forms import RegisterForm, OrderForm, AppointmentForm


def home(request):
    injectors = Injector.objects.filter(is_available=True)[:6]
    services = ServiceType.objects.filter(is_active=True)[:4]
    return render(request, 'main/home.html', {'injectors': injectors, 'services': services})


def injectors_list(request):
    brand = request.GET.get('brand', '')
    condition = request.GET.get('condition', '')
    injectors = Injector.objects.filter(is_available=True)
    if brand:
        injectors = injectors.filter(brand__icontains=brand)
    if condition:
        injectors = injectors.filter(condition=condition)
    brands = Injector.objects.filter(is_available=True).values_list('brand', flat=True).distinct()
    return render(request, 'main/injectors.html', {
        'injectors': injectors,
        'brands': brands,
        'selected_brand': brand,
        'selected_condition': condition,
        'conditions': Injector.CONDITION_CHOICES,
    })


def injector_detail(request, pk):
    injector = get_object_or_404(Injector, pk=pk, is_available=True)
    return render(request, 'main/injector_detail.html', {'injector': injector})


@login_required
def buy_injector(request, pk):
    injector = get_object_or_404(Injector, pk=pk, is_available=True)
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.injector = injector
            order.total_price = injector.price * order.quantity
            order.save()
            messages.success(request, f'Заказ #{order.id} успешно оформлен! Мы свяжемся с вами.')
            return redirect('my_orders')
    else:
        form = OrderForm()
    return render(request, 'main/buy.html', {'injector': injector, 'form': form})


def services_list(request):
    services = ServiceType.objects.filter(is_active=True)
    return render(request, 'main/services.html', {'services': services})


@login_required
def book_service(request, pk):
    service = get_object_or_404(ServiceType, pk=pk, is_active=True)
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.service = service
            appointment.save()
            messages.success(request, 'Вы успешно записались! Ждём вас.')
            return redirect('my_appointments')
    else:
        form = AppointmentForm()
    return render(request, 'main/book.html', {'service': service, 'form': form})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'main/my_orders.html', {'orders': orders})


@login_required
def my_appointments(request):
    appointments = Appointment.objects.filter(user=request.user)
    return render(request, 'main/my_appointments.html', {'appointments': appointments})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.first_name}!')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'main/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.first_name or user.username}!')
            return redirect(request.GET.get('next', 'home'))
    else:
        form = AuthenticationForm()
    return render(request, 'main/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')
