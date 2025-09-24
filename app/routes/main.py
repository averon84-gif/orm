# app/routes/main.py

from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models.user import User
from app.models.post import Post

# СОЗДАЕМ BLUEPRINT - ГРУППУ СВЯЗАННЫХ МАРШРУТОВ
# 'main' - имя blueprint (для внутреннего использования)
# __name__ - имя модуля (для поиска шаблонов)
main_bp = Blueprint('main', __name__)

# МАРШРУТ ДЛЯ ГЛАВНОЙ СТРАНИЦЫ
@main_bp.route('/')
def index():
    """
    ГЛАВНАЯ СТРАНИЦА
    Обрабатывает GET запросы на корневой URL (/)
    """
    # render_template - отображает HTML-шаблон
    return render_template('index.html', title='Главная страница')

# МАРШРУТ ДЛЯ СПИСКА ПОЛЬЗОВАТЕЛЕЙ
@main_bp.route('/users')
def users_list():
    """
    СТРАНИЦА СО СПИСКОМ ВСЕХ ПОЛЬЗОВАТЕЛЕЙ
    Демонстрирует чтение данных из базы
    """
    # User.query.all() - получаем ВСЕХ пользователей из базы
    users = User.query.all()
    
    # Передаем список пользователей в шаблон
    return render_template('users.html', users=users, title='Список пользователей')

# МАРШРУТ ДЛЯ СОЗДАНИЯ ПОЛЬЗОВАТЕЛЯ (ФОРМА)
@main_bp.route('/create-user', methods=['GET', 'POST'])
def create_user():
    """
    СТРАНИЦА СОЗДАНИЯ ПОЛЬЗОВАТЕЛЯ
    Обрабатывает и GET (показать форму) и POST (обработать данные формы)
    """
    
    # ЕСЛИ ЗАПРОС POST - ОБРАБАТЫВАЕМ ДАННЫЕ ФОРМЫ
    if request.method == 'POST':
        # request.form - словарь с данными из HTML-формы
        username = request.form.get('username')
        email = request.form.get('email')
        
        # 🔹 ПРОВЕРКА ВАЛИДНОСТИ ДАННЫХ
        if not username or not email:
            flash('Все поля обязательны для заполнения!', 'error')
            return render_template('create_user.html')
        
        # 🔹 ПРОВЕРКА УНИКАЛЬНОСТИ USERNAME
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash('Пользователь с таким именем уже существует!', 'error')
            return render_template('create_user.html')
        
        # 🔹 СОЗДАНИЕ И СОХРАНЕНИЕ НОВОГО ПОЛЬЗОВАТЕЛЯ
        try:
            new_user = User(username=username, email=email)
            db.session.add(new_user)
            db.session.commit()
            
            flash(f'Пользователь {username} успешно создан!', 'success')
            return redirect(url_for('main.users_list'))
            
        except Exception as e:
            # 🔹 ОБРАБОТКА ОШИБОК БАЗЫ ДАННЫХ
            db.session.rollback()  # Откатываем изменения в случае ошибки
            flash(f'Ошибка при создании пользователя: {str(e)}', 'error')
    
    # ЕСЛИ ЗАПРОС GET - ПОКАЗЫВАЕМ ФОРМУ
    return render_template('create_user.html', title='Создать пользователя')

# МАРШРУТ ДЛЯ ПОКАЗА ПОЛЬЗОВАТЕЛЯ И ЕГО ПОСТОВ
@main_bp.route('/user/<int:user_id>')
def user_detail(user_id):
    """
    СТРАНИЦА КОНКРЕТНОГО ПОЛЬЗОВАТЕЛЯ
    Показывает пользователя и все его посты
    Демонстрирует работу со связями между моделями
    """
    # 🔹 ПОЛУЧАЕМ ПОЛЬЗОВАТЕЛЯ ПО ID ИЛИ ВОЗВРАЩАЕМ 404
    user = User.query.get_or_404(user_id)
    
    # 🔹 ПОЛУЧАЕМ ПОСТЫ ЭТОГО ПОЛЬЗОВАТЕЛЯ ЧЕРЕЗ СВЯЗЬ
    # Благодаря relationship, у пользователя есть атрибут .posts
    posts = user.posts  # SQLAlchemy автоматически выполнит нужный SQL-запрос
    
    return render_template('user_detail.html', 
                         user=user, 
                         posts=posts, 
                         title=f'Пользователь {user.username}')
