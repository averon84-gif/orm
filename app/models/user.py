# app/models/user.py

# Импортируем экземпляр db из основного пакета приложения
from app import db
from datetime import datetime

class User(db.Model):
    """
    МОДЕЛЬ ПОЛЬЗОВАТЕЛЯ
    Представляет таблицу 'users' в базе данных
    Наследуется от db.Model - базового класса SQLAlchemy
    """
    
    # ИМЯ ТАБЛИЦЫ В БАЗЕ ДАННЫХ
    # Если не указать, SQLAlchemy сгенерирует имя автоматически
    __tablename__ = 'users'
    
    # 🔹 ПОЛЕ ID - ПЕРВИЧНЫЙ КЛЮЧ
    # primary_key=True - уникальный идентификатор записи
    # Автоматически инкрементируется (1, 2, 3, ...)
    id = db.Column(db.Integer, primary_key=True)
    
    # 🔹 ПОЛЕ USERNAME - ИМЯ ПОЛЬЗОВАТЕЛЯ
    # String(80) - строка максимальной длиной 80 символов
    # unique=True - не может быть двух пользователей с одинаковым именем
    # nullable=False - поле обязательно для заполнения
    username = db.Column(db.String(80), unique=True, nullable=False)
    
    # 🔹 ПОЛЕ EMAIL - ЭЛЕКТРОННАЯ ПОЧТА
    # String(120) - email обычно длиннее username
    email = db.Column(db.String(120), unique=True, nullable=False)
    
    # 🔹 ПОЛЕ CREATED_AT - ДАТА СОЗДАНИЯ
    # DateTime - тип данных "дата и время"
    # default=datetime.utcnow - значение по умолчанию (текущее время UTC)
    # utcnow вместо now() - важно для правильной работы с временными зонами
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 🔹 СВЯЗЬ С ПОСТАМИ (будет установлена позже в __init__.py моделей)
    # Это виртуальное поле, которое не существует в базе данных
    # Оно позволяет удобно работать со связанными объектами
    # posts = db.relationship('Post', backref='author', lazy=True)
    
    def __repr__(self):
        """
        МАГИЧЕСКИЙ МЕТОД ДЛЯ СТРОКОВОГО ПРЕДСТАВЛЕНИЯ ОБЪЕКТА
        Вызывается когда мы делаем print(user) или str(user)
        """
        return f'<User {self.username}>'
    
    def to_dict(self):
        """
        МЕТОД ДЛЯ СЕРИАЛИЗАЦИИ ОБЪЕКТА В СЛОВАРЬ
        Очень полезно для API - преобразуем объект в JSON-формат
        """
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def save(self):
        """
        УДОБНЫЙ МЕТОД ДЛЯ СОХРАНЕНИЯ ОБЪЕКТА
        Инкапсулирует логику работы с сессией
        """
        db.session.add(self)
        db.session.commit()
        return self
