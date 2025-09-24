# app/models/post.py

from app import db
from datetime import datetime

class Post(db.Model):
    """
    МОДЕЛЬ ПОСТА/СТАТЬИ
    Демонстрирует связь "один-ко-многим" с пользователем
    """
    
    __tablename__ = 'posts'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # ЗАГОЛОВОК ПОСТА
    title = db.Column(db.String(100), nullable=False)
    
    # СОДЕРЖАНИЕ ПОСТА
    # Text - тип для длинного текста (в отличие от String)
    content = db.Column(db.Text, nullable=False)
    
    # ДАТА СОЗДАНИЯ ПОСТА
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 🔹 ВНЕШНИЙ КЛЮЧ - СВЯЗЬ С ПОЛЬЗОВАТЕЛЕМ
    # db.ForeignKey('users.id') - ссылается на поле id в таблице users
    # Это реальное поле в базе данных, которое создает связь между таблицами
    author_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    # 🔹 ОБРАТНАЯ СВЯЗЬ (будет установлена позже)
    # author = db.relationship('User', backref=db.backref('posts', lazy=True))
    
    def __repr__(self):
        return f'<Post {self.title}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'author_id': self.author_id
        }
