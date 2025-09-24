# config.py

import os
from datetime import timedelta

# ОПРЕДЕЛЯЕМ БАЗОВЫЙ ПУТЬ К ПРОЕКТУ
# os.path.abspath - получаем абсолютный путь к файлу
# os.path.dirname(__file__) - путь к директории, где находится этот файл
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    """БАЗОВАЯ КОНФИГУРАЦИЯ - настройки, общие для всех сред"""
    
    # СЕКРЕТНЫЙ КЛЮЧ - критически важная настройка безопасности
    # Используется для подписи cookies, токенов и т.д.
    # os.environ.get() - пытаемся получить из переменных окружения (безопаснее)
    # or 'dev-secret-key' - fallback значение для разработки
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    
    # ОТКЛЮЧАЕМ СИСТЕМУ ТРЕКИНГА ИЗМЕНЕНИЙ SQLAlchemy
    # Эта функция устарела и может замедлять приложение
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    """КОНФИГУРАЦИЯ РАЗРАБОТКИ - настройки для локальной разработки"""
    
    # ВКЛЮЧАЕМ РЕЖИМ ОТЛАДКИ
    # Показывает подробные ошибки, автоматическая перезагрузка при изменениях
    DEBUG = True
    
    # НАСТРАИВАЕМ ПОДКЛЮЧЕНИЕ К БАЗЕ ДАННЫХ ДЛЯ РАЗРАБОТКИ
    # SQLite - простая файловая база данных, идеальна для разработки
    # os.path.join(basedir, 'app.db') - создаем файл базы в корне проекта
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')

class ProductionConfig(Config):
    """ПРОДАКШЕН КОНФИГУРАЦИЯ - настройки для боевого сервера"""
    
    # В ПРОДАКШЕНЕ ОТКЛЮЧАЕМ РЕЖИМ ОТЛАДКИ!
    DEBUG = False
    
    # ИСПОЛЬЗУЕМ СЕРЬЕЗНУЮ БАЗУ ДАННЫХ (PostgreSQL, MySQL)
    # DATABASE_URL обычно устанавливается хостинг-провайдером
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')

# СЛОВАРЬ ДЛЯ БЫСТРОГО ДОСТУПА К КОНФИГУРАЦИЯМ
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig  # конфигурация по умолчанию
}
