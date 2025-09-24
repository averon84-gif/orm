# app/__init__.py

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Импортируем наши конфигурации
from config import DevelopmentConfig, config

# СОЗДАЕМ ЭКЗЕМПЛЯР SQLAlchemy БЕЗ ПРИВЯЗКИ К ПРИЛОЖЕНИЮ
# Это называется "паттерн фабрики приложений" - рекомендуемый подход в Flask
db = SQLAlchemy()

def create_app(config_name='default'):
    """
    ФАБРИКА ПРИЛОЖЕНИЙ - функция, которая создает и настраивает приложение
    
    Args:
        config_name (str): имя конфигурации ('development', 'production')
    
    Returns:
        Flask: настроенное приложение Flask
    """
    
    # СОЗДАЕМ ЭКЗЕМПЛЯР ПРИЛОЖЕНИЯ FLASK
    # __name__ - имя текущего модуля
    app = Flask(__name__)
    
    # ЗАГРУЖАЕМ КОНФИГУРАЦИЮ ИЗ config.py
    # from_object - загружаем настройки из объекта класса
    app.config.from_object(DevelopmentConfig)
    
    # ИНИЦИАЛИЗИРУЕМ РАСШИРЕНИЯ С НАШИМ ПРИЛОЖЕНИЕМ
    # Теперь db знает о нашем приложении и может работать с ним
    db.init_app(app)
    
    # РЕГИСТРИРУЕМ МОДЕЛИ - ОЧЕНЬ ВАЖНЫЙ МОМЕНТ!
    # Импортируем модели ПОСЛЕ создания db, но ДО создания таблиц
    # Это нужно, чтобы SQLAlchemy узнал о наших моделях
    from app.models import user, post
    
    # РЕГИСТРИРУЕМ BLUEPRINTS (МОДУЛИ МАРШРУТОВ)
    # Blueprints - это способ организовать маршруты в логические группы
    from app.routes.main import main_bp
    from app.routes.api import api_bp
    
    # register_blueprint - подключаем наши модули маршрутов к приложению
    app.register_blueprint(main_bp)  # основные маршруты
    
    # url_prefix='/api' - все маршруты в этом blueprint будут начинаться с /api
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # СОЗДАЕМ ТАБЛИЦЫ В БАЗЕ ДАННЫХ
    # with app.app_context(): - создаем контекст приложения (обязательно!)
    with app.app_context():
        # db.create_all() - создает все таблицы, определенные в моделях
        db.create_all()
        print(f"Приложение инициализировано с конфигурацией: {DevelopmentConfig}")
    
    return app