from app import app, db, Todo
from datetime import datetime, timedelta

with app.app_context():
    # Создать таблицы
    db.create_all()
    
    # Добавить тестовые данные
    sample_todos = [
        Todo(
            title='Изучить Docker',
            description='Освоить основы Docker и Docker Compose',
            completed=True,
            due_date=(datetime.now() + timedelta(days=7)).date()
        ),
        Todo(
            title='Создать Flask приложение',
            description='Разработать веб-приложение на Flask',
            completed=False,
            due_date=(datetime.now() + timedelta(days=3)).date()
        ),
        Todo(
            title='Настроить PostgreSQL',
            description='Настроить базу данных и подключение',
            completed=False,
            due_date=(datetime.now() + timedelta(days=1)).date()
        ),
        Todo(
            title='Деплой на сервер',
            description='Задеплоить приложение на удаленный сервер',
            completed=False,
            due_date=(datetime.now() + timedelta(days=14)).date()
        )
    ]
    
    for todo in sample_todos:
        db.session.add(todo)
    
    db.session.commit()
    print("База данных инициализирована!")
    print("Добавлено задач:", Todo.query.count())