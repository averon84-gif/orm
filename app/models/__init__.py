# app/models/__init__.py

# ИМПОРТИРУЕМ ВСЕ МОДЕЛИ ДЛЯ УДОБНОГО ДОСТУПА
from app.models.user import User
from app.models.post import Post

# Теперь можно делать: from app.models import User, Post

# 🔹 УСТАНАВЛИВАЕМ СВЯЗИ МЕЖДУ МОДЕЛЯМИ
# Это нужно делать ПОСЛЕ того как все модели объявлены
from app import db

# УСТАНАВЛИВАЕМ СВЯЗЬ ОДИН-КО-МНОГИМ
# Один пользователь (User) может иметь много постов (Post)

User.posts = db.relationship(
    'Post',                          # Связанная модель
    backref='author',                # Обратная ссылка в модели Post
    lazy=True,                       # Как загружать связанные объекты
    cascade='all, delete-orphan'     # Автоматическое удаление связанных постов
)

# Теперь мы можем делать:
# user = User.query.get(1)
# user.posts  # [<Post1>, <Post2>] - все посты пользователя
# 
# post = Post.query.get(1)
# post.author  # <User username> - автор поста
