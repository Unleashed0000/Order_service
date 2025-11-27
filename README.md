# Order Service API

Сервис управления заказами, реализованный на **FastAPI** с использованием **SQLAlchemy 2.0** и **SQLite**.


- ✅ RESTful API для управления заказами и товарами
- ✅ Иерархические категории товаров с оптимизацией запросов
- ✅ Транзакционная безопасность (row-level locking для предотвращения race conditions)
- ✅ Миграции БД через Alembic


### Требования

- Python 3.11+

### 1. Клонирование и установка

```powershell
# Клонируем проект

# Создаём виртуальное окружение
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Установка зависимостей

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Инициализация базы данных

```powershell
# Применить все миграции
alembic upgrade head

# Заполнить БД тестовыми данными
python seed_db.py
```

### 4. Запуск приложения

```powershell
# Development режим (с auto-reload)
uvicorn app.main:app --reload --port 8000

```

Приложение будет доступно на `http://localhost:8000`

**API документация (Swagger UI)**: http://localhost:8000/docs

### 5. Запуск тестов

```powershell
# Все тесты с подробным выводом
pytest tests/ -v


```

## 🏗️ Архитектура

### Слои приложения

```
FastAPI Endpoints (api/orders.py, api/products.py)
        ↓
    CRUD Layer (crud.py)
        ↓
SQLAlchemy ORM (models.py)
        ↓
    Database Engine
```

## 🔒 Безопасность и оптимизация

### Транзакции и Locking

CRUD операция `add_product_to_order()` использует:
- **Транзакции** (`db.begin()`) для атомарности
- **Row-Level Locking** (`with_for_update()`) для предотвращения race conditions
- **Проверка стока** перед декрементом

Это гарантирует, что никогда не произойдет перепродажа товара при одновременных заказах.

### Иерархия категорий

Категории оптимизированы для быстрых запросов:
- **Materialized Path** (`path` колонка): строка типа "1/5/12"
- **Depth** (`depth` колонка): глубина в иерархии
- **Индексы**: на `path` для быстрого поиска
