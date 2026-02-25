#!/bin/bash
# ============================================
# InjectorPro — Скрипт запуска на Render
# ============================================

set -e

echo "📦 Устанавливаем зависимости..."
pip install -r requirements.txt

echo "🗃️  Применяем миграции..."
python manage.py makemigrations --no-input
python manage.py migrate --no-input

echo "🖼️  Собираем статику..."
python manage.py collectstatic --no-input

echo "👤 Создаём суперпользователя (если не существует)..."
python manage.py shell << 'PYTHON'
from django.contrib.auth import get_user_model
from django.conf import settings

User = get_user_model()
username = settings.DJANGO_SUPERUSER_USERNAME
email = settings.DJANGO_SUPERUSER_EMAIL
password = settings.DJANGO_SUPERUSER_PASSWORD

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"✅ Суперпользователь '{username}' создан")
else:
    print(f"ℹ️  Суперпользователь '{username}' уже существует")
PYTHON

echo "🚀 Запускаем Gunicorn..."
exec gunicorn injector_service.wsgi:application \
    --bind 0.0.0.0:${PORT:-8000} \
    --workers 2 \
    --log-file -
