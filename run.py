# run.py
from flask import Flask, config
from flask_sqlalchemy import SQLAlchemy
import os

from app import create_app


# СОЗДАЕМ ПРИЛОЖЕНИЕ С ПОМОЩЬЮ НАШЕЙ ФАБРИКИ
# os.getenv('FLASK_CONFIG') - пытаемся получить конфигурацию из переменной окружения
# or 'default' - если переменной нет, используем конфигурацию по умолчанию
app = create_app(os.getenv('FLASK_CONFIG') or 'default')

# ЭТОТ БЛОК ВЫПОЛНЯЕТСЯ ТОЛЬКО ПРИ ПРЯМОМ ЗАПУСКЕ ФАЙЛА
# При импорте этого файла в других местах код не выполнится
if __name__ == '__main__':
    # ЗАПУСКАЕМ ВЕБ-СЕРВЕР
    # debug=True - включение режима отладки (только для разработки!)
    # host='0.0.0.0' - сервер будет доступен с других устройств в сети
    # port=5000 - порт по умолчанию для Flask
    app.run(debug=True, host='0.0.0.0', port=5000)