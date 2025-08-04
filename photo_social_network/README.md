# Photo Social Network Backend

## Технологии
- Python 3.x
- Django 3+
- Django REST Framework
- PostgreSQL
- PyCharm

## Установка

1. Клонируй репозиторий (если используется)
2. Создай виртуальное окружение:
   python3 -m venv venv
   source venv/bin/activate
3. Установи зависимости:
pip install -r requirements.txt
4. Настрой PostgreSQL (создай БД и пользователя)
5. Измени DATABASES в config/settings.py
6. Выполни миграции:
python manage.py makemigrations
python manage.py migrate
7. Создай суперпользователя:
python manage.py createsuperuser
8. Запусти сервер:
python manage.py runserver

## Доступ

- API: http://127.0.0.1:8000/api/posts/
- Админка: http://127.0.0.1:8000/admin

## Особенности

- Aвторизация обязательна для всех действий
- Редактирование поста — только автором
- Комментарии и лайки — только авторизованными пользователями
- При детальном просмотре поста — отображаются комментарии и количество лайков
