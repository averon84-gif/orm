# app/routes/api.py

from flask import Blueprint, jsonify, request
from app import db
from app.models.user import User
from app.models.post import Post

# СОЗДАЕМ BLUEPRINT ДЛЯ API
# url_prefix будет добавлен в app/__init__.py
api_bp = Blueprint('api', __name__)

# 🔹 API ДЛЯ РАБОТЫ С ПОЛЬЗОВАТЕЛЯМИ

@api_bp.route('/users', methods=['GET'])
def get_users():
    """
    API: ПОЛУЧИТЬ СПИСОК ВСЕХ ПОЛЬЗОВАТЕЛЕЙ
    Возвращает JSON вместо HTML
    """
    users = User.query.all()
    
    # Используем метод to_dict() для сериализации объектов
    return jsonify({
        'success': True,
        'count': len(users),
        'users': [user.to_dict() for user in users]
    })

@api_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    API: ПОЛУЧИТЬ КОНКРЕТНОГО ПОЛЬЗОВАТЕЛЯ
    """
    # get_or_404 - если пользователь не найден, автоматически вернет 404
    user = User.query.get_or_404(user_id)
    
    return jsonify({
        'success': True,
        'user': user.to_dict()
    })

@api_bp.route('/users', methods=['POST'])
def create_user():
    """
    API: СОЗДАТЬ НОВОГО ПОЛЬЗОВАТЕЛЯ
    Принимает JSON вместо формы
    """
    # 🔹 ПАРСИМ JSON ИЗ ТЕЛА ЗАПРОСА
    data = request.get_json()
    
    # 🔹 ПРОВЕРЯЕМ НАЛИЧИЕ ОБЯЗАТЕЛЬНЫХ ПОЛЕЙ
    if not data or not data.get('username') or not data.get('email'):
        return jsonify({
            'success': False,
            'error': 'Необходимы username и email'
        }), 400  # 400 Bad Request
    
    # 🔹 ПРОВЕРЯЕМ УНИКАЛЬНОСТЬ
    if User.query.filter_by(username=data['username']).first():
        return jsonify({
            'success': False,
            'error': 'Пользователь с таким именем уже существует'
        }), 409  # 409 Conflict
    
    # 🔹 СОЗДАЕМ И СОХРАНЯЕМ ПОЛЬЗОВАТЕЛЯ
    try:
        user = User(username=data['username'], email=data['email'])
        db.session.add(user)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'user': user.to_dict()
        }), 201  # 201 Created
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500  # 500 Internal Server Error

# 🔹 API ДЛЯ РАБОТЫ С ПОСТАМИ

@api_bp.route('/users/<int:user_id>/posts', methods=['GET'])
def get_user_posts(user_id):
    """
    API: ПОЛУЧИТЬ ВСЕ ПОСТЫ КОНКРЕТНОГО ПОЛЬЗОВАТЕЛЯ
    Демонстрирует работу со связями через API
    """
    user = User.query.get_or_404(user_id)
    posts = Post.query.filter_by(author_id=user_id).all()
    
    return jsonify({
        'success': True,
        'user': user.username,
        'posts': [post.to_dict() for post in posts]
    })

@api_bp.route('/users/<int:user_id>/posts', methods=['POST'])
def create_post(user_id):
    """
    API: СОЗДАТЬ ПОСТ ДЛЯ ПОЛЬЗОВАТЕЛЯ
    """
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    
    if not data or not data.get('title') or not data.get('content'):
        return jsonify({'error': 'Необходимы title и content'}), 400
    
    try:
        post = Post(
            title=data['title'],
            content=data['content'],
            author_id=user_id
        )
        db.session.add(post)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'post': post.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
