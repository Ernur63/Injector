from django.db import models
from django.contrib.auth.models import User


class Injector(models.Model):
    """Форсунка на продажу"""
    CONDITION_CHOICES = [
        ('new', 'Новая'),
        ('restored', 'Восстановленная'),
        ('used', 'Б/У'),
    ]

    name = models.CharField(max_length=200, verbose_name='Название')
    brand = models.CharField(max_length=100, verbose_name='Бренд')
    part_number = models.CharField(max_length=100, blank=True, verbose_name='Артикул')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена (сом)')
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='new', verbose_name='Состояние')
    stock = models.PositiveIntegerField(default=0, verbose_name='В наличии')
    image = models.ImageField(upload_to='injectors/', blank=True, null=True, verbose_name='Фото')
    is_available = models.BooleanField(default=True, verbose_name='Доступна')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Форсунка'
        verbose_name_plural = 'Форсунки'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand} - {self.name}"


class ServiceType(models.Model):
    """Вид обслуживания"""
    name = models.CharField(max_length=200, verbose_name='Название услуги')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена (сом)')
    duration = models.PositiveIntegerField(verbose_name='Длительность (мин)', default=60)
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name='Фото')
    is_active = models.BooleanField(default=True, verbose_name='Активна')

    class Meta:
        verbose_name = 'Вид обслуживания'
        verbose_name_plural = 'Виды обслуживания'

    def __str__(self):
        return self.name


class Order(models.Model):
    """Заказ форсунки"""
    STATUS_CHOICES = [
        ('pending', 'Ожидает'),
        ('confirmed', 'Подтверждён'),
        ('shipped', 'Отправлен'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменён'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    injector = models.ForeignKey(Injector, on_delete=models.CASCADE, verbose_name='Форсунка')
    quantity = models.PositiveIntegerField(default=1, verbose_name='Количество')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сумма')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='Статус')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    address = models.TextField(verbose_name='Адрес доставки')
    comment = models.TextField(blank=True, verbose_name='Комментарий')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f"Заказ #{self.id} — {self.user.username}"


class Appointment(models.Model):
    """Запись на обслуживание"""
    STATUS_CHOICES = [
        ('pending', 'Ожидает'),
        ('confirmed', 'Подтверждён'),
        ('in_progress', 'В работе'),
        ('done', 'Выполнен'),
        ('cancelled', 'Отменён'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    service = models.ForeignKey(ServiceType, on_delete=models.CASCADE, verbose_name='Услуга')
    date = models.DateField(verbose_name='Дата')
    time = models.TimeField(verbose_name='Время')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='Статус')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    car_model = models.CharField(max_length=100, verbose_name='Модель авто')
    comment = models.TextField(blank=True, verbose_name='Комментарий')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Запись'
        verbose_name_plural = 'Записи на обслуживание'
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.user.username} — {self.service.name} — {self.date}"
