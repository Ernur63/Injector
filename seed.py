"""
Скрипт для создания тестовых данных.
Запуск: python manage.py shell < seed.py
"""
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'injector_service.settings')

import django
django.setup()

from main.models import Injector, ServiceType

# Тестовые услуги
services = [
    {
        'name': 'Ультразвуковая чистка форсунок',
        'description': 'Профессиональная чистка форсунок на ультразвуковой установке. Удаляем отложения, смолу и загрязнения. Восстанавливаем характеристики до заводских.',
        'price': 1500,
        'duration': 90,
    },
    {
        'name': 'Диагностика форсунок',
        'description': 'Компьютерная диагностика работы форсунок. Проверка производительности, герметичности и угла распыла. Подробный отчёт с рекомендациями.',
        'price': 800,
        'duration': 45,
    },
    {
        'name': 'Промывка топливной системы',
        'description': 'Комплексная промывка всей топливной системы: форсунки, топливный насос, рейка давления. Улучшает расход топлива и динамику.',
        'price': 2500,
        'duration': 120,
    },
    {
        'name': 'Замена форсунок',
        'description': 'Замена форсунок с установкой новых или восстановленных. Включает диагностику до и после установки, проверку на стенде.',
        'price': 3000,
        'duration': 150,
    },
    {
        'name': 'Регулировка форсунок',
        'description': 'Регулировка давления и производительности форсунок на стенде. Балансировка потока топлива между всеми форсунками.',
        'price': 2000,
        'duration': 60,
    },
]

for s in services:
    ServiceType.objects.get_or_create(name=s['name'], defaults=s)
    print(f"✅ Услуга: {s['name']}")

# Тестовые форсунки
injectors = [
    {
        'name': 'Форсунка дизельная Common Rail',
        'brand': 'Bosch',
        'part_number': '0445110xxx',
        'description': 'Оригинальная дизельная форсунка Common Rail. Подходит для Toyota Hilux, Land Cruiser, HiAce с двигателями 1KD, 2KD. Точное распыление, экономия топлива.',
        'price': 18000,
        'condition': 'new',
        'stock': 5,
    },
    {
        'name': 'Форсунка бензиновая GDI',
        'brand': 'Denso',
        'part_number': '2359xx',
        'description': 'Прямоспрысковая бензиновая форсунка GDI. Для Mitsubishi, Honda, Toyota с прямым впрыском. Высокое давление до 200 бар.',
        'price': 12000,
        'condition': 'new',
        'stock': 8,
    },
    {
        'name': 'Форсунка Common Rail восстановленная',
        'brand': 'Delphi',
        'part_number': 'BEBE4D xxx',
        'description': 'Восстановленная форсунка прошла полный цикл: разборка, чистка, замена распылителя, калибровка. Гарантия 6 месяцев.',
        'price': 8500,
        'condition': 'restored',
        'stock': 12,
    },
    {
        'name': 'Форсунка MPI мультипоинт',
        'brand': 'Siemens VDO',
        'part_number': 'A2C xxx',
        'description': 'Многоточечная бензиновая форсунка. Универсальная, подходит для большинства европейских авто Volkswagen, BMW, Mercedes, Audi.',
        'price': 5500,
        'condition': 'new',
        'stock': 20,
    },
    {
        'name': 'Пьезоэлектрическая форсунка',
        'brand': 'Bosch',
        'part_number': '0445116 xxx',
        'description': 'Пьезофорсунка нового поколения для Common Rail систем. Скорость срабатывания 0.1 мс. Для BMW, Mercedes с двигателями Euro 5/6.',
        'price': 35000,
        'condition': 'new',
        'stock': 3,
    },
    {
        'name': 'Форсунка Toyota 1KD-FTV',
        'brand': 'Toyota / Denso',
        'part_number': '23670-0L050',
        'description': 'Оригинальная форсунка для Toyota с двигателем 1KD-FTV. Идеально подходит для Hilux Surf, Land Cruiser Prado 120, HiAce.',
        'price': 22000,
        'condition': 'new',
        'stock': 4,
    },
]

for inj in injectors:
    Injector.objects.get_or_create(name=inj['name'], brand=inj['brand'], defaults=inj)
    print(f"✅ Форсунка: {inj['brand']} {inj['name']}")

print("\n🎉 Тестовые данные загружены!")
