import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'injector_service.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.conf import settings
from main.models import Injector, ServiceType

# Создание суперпользователя
User = get_user_model()
username = settings.DJANGO_SUPERUSER_USERNAME
email = settings.DJANGO_SUPERUSER_EMAIL
password = settings.DJANGO_SUPERUSER_PASSWORD

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
    print(f"Суперпользователь '{username}' создан")
else:
    print(f"Суперпользователь '{username}' уже существует")

# Услуги
services = [
    {'name': 'Ультразвуковая чистка форсунок', 'description': 'Профессиональная чистка форсунок на ультразвуковой установке.', 'price': 1500, 'duration': 90},
    {'name': 'Диагностика форсунок', 'description': 'Компьютерная диагностика работы форсунок.', 'price': 800, 'duration': 45},
    {'name': 'Промывка топливной системы', 'description': 'Комплексная промывка всей топливной системы.', 'price': 2500, 'duration': 120},
    {'name': 'Замена форсунок', 'description': 'Замена форсунок с установкой новых или восстановленных.', 'price': 3000, 'duration': 150},
    {'name': 'Регулировка форсунок', 'description': 'Регулировка давления и производительности форсунок на стенде.', 'price': 2000, 'duration': 60},
]
for s in services:
    ServiceType.objects.get_or_create(name=s['name'], defaults=s)
    print(f"Услуга: {s['name']}")

# Форсунки
injectors = [
    {'name': 'Форсунка дизельная Common Rail', 'brand': 'Bosch', 'part_number': '0445110xxx', 'description': 'Оригинальная дизельная форсунка Common Rail.', 'price': 18000, 'condition': 'new', 'stock': 5},
    {'name': 'Форсунка бензиновая GDI', 'brand': 'Denso', 'part_number': '2359xx', 'description': 'Прямоспрысковая бензиновая форсунка GDI.', 'price': 12000, 'condition': 'new', 'stock': 8},
    {'name': 'Форсунка Common Rail восстановленная', 'brand': 'Delphi', 'part_number': 'BEBE4D xxx', 'description': 'Восстановленная форсунка. Гарантия 6 месяцев.', 'price': 8500, 'condition': 'restored', 'stock': 12},
    {'name': 'Форсунка MPI мультипоинт', 'brand': 'Siemens VDO', 'part_number': 'A2C xxx', 'description': 'Многоточечная бензиновая форсунка.', 'price': 5500, 'condition': 'new', 'stock': 20},
    {'name': 'Пьезоэлектрическая форсунка', 'brand': 'Bosch', 'part_number': '0445116 xxx', 'description': 'Пьезофорсунка нового поколения для Common Rail систем.', 'price': 35000, 'condition': 'new', 'stock': 3},
    {'name': 'Форсунка Toyota 1KD-FTV', 'brand': 'Toyota / Denso', 'part_number': '23670-0L050', 'description': 'Оригинальная форсунка для Toyota 1KD-FTV.', 'price': 22000, 'condition': 'new', 'stock': 4},
]
for inj in injectors:
    Injector.objects.get_or_create(name=inj['name'], brand=inj['brand'], defaults=inj)
    print(f"Форсунка: {inj['brand']} {inj['name']}")

print("Готово!")