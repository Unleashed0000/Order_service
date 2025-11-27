"""
Скрипт для заполнения БД тестовыми данными.

Использование:
    python seed_db.py
"""

from app.database import SessionLocal, engine, Base
from app import models

def seed_database():
    """Создаёт таблицы и добавляет тестовые данные."""
    
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        if db.query(models.Category).count() > 0:
            print("✓ БД уже содержит данные. Пропуск...")
            return
        
        # ===== Категории =====
        cat_home = models.Category(name="Бытовая техника", parent_id=None, path="1", depth=0)
        db.add(cat_home)
        db.flush()
        
        cat_washing = models.Category(name="Стиральные машины", parent_id=cat_home.id, path="1.1", depth=1)
        cat_fridge = models.Category(name="Холодильники", parent_id=cat_home.id, path="1.2", depth=1)
        cat_tv = models.Category(name="Телевизоры", parent_id=cat_home.id, path="1.3", depth=1)
        
        cat_fridge_one = models.Category(name="Однокамерные", parent_id=cat_fridge.id, path="1.2.1", depth=2)
        cat_fridge_two = models.Category(name="Двухкамерные", parent_id=cat_fridge.id, path="1.2.2", depth=2)
        
        db.add_all([cat_washing, cat_fridge, cat_tv, cat_fridge_one, cat_fridge_two])
        db.flush()
        
        cat_comp = models.Category(name="Компьютеры", parent_id=None, path="2", depth=0)
        db.add(cat_comp)
        db.flush()
        
        cat_laptop = models.Category(name="Ноутбуки", parent_id=cat_comp.id, path="2.1", depth=1)
        cat_monoblock = models.Category(name="Моноблоки", parent_id=cat_comp.id, path="2.2", depth=1)
        
        cat_laptop_17 = models.Category(name="17 дюймов", parent_id=cat_laptop.id, path="2.1.1", depth=2)
        cat_laptop_19 = models.Category(name="19 дюймов", parent_id=cat_laptop.id, path="2.1.2", depth=2)
        
        db.add_all([cat_laptop, cat_monoblock, cat_laptop_17, cat_laptop_19])
        db.commit()
        
        # ===== Товары =====
        prod_washing = models.Product(
            name="Стиральная машина LG WM-2077ND",
            quantity=8,
            price=28500.00,
            category_id=cat_washing.id
        )
        prod_fridge_one = models.Product(
            name="Холодильник ATLANT МХ-2823",
            quantity=5,
            price=15000.00,
            category_id=cat_fridge_one.id
        )
        prod_fridge_two = models.Product(
            name="Холодильник Samsung RF-56J9041SR",
            quantity=3,
            price=45000.00,
            category_id=cat_fridge_two.id
        )
        prod_tv = models.Product(
            name="Телевизор Sony KDL-43WF805",
            quantity=6,
            price=32000.00,
            category_id=cat_tv.id
        )
        prod_laptop = models.Product(
            name="Ноутбук ASUS VivoBook 17",
            quantity=10,
            price=55000.00,
            category_id=cat_laptop_17.id
        )
        prod_monoblock = models.Product(
            name="Apple iMac 27-inch",
            quantity=2,
            price=120000.00,
            category_id=cat_monoblock.id
        )
        
        db.add_all([prod_washing, prod_fridge_one, prod_fridge_two, prod_tv, prod_laptop, prod_monoblock])
        db.flush()
        
        # ===== Клиенты =====
        client1 = models.Client(
            name="Иван Петров",
            address="Москва, ул. Пушкина, 10"
        )
        client2 = models.Client(
            name="Мария Сидорова",
            address="Санкт-Петербург, ул. Невского проспекта, 25"
        )
        client3 = models.Client(
            name="Александр Волков",
            address="Казань, ул. Баумана, 15"
        )
        
        db.add_all([client1, client2, client3])
        db.flush()
        
        # ===== Заказы =====
        order1 = models.Order(client_id=client1.id)
        order2 = models.Order(client_id=client2.id)
        order3 = models.Order(client_id=client3.id)
        
        db.add_all([order1, order2, order3])
        db.flush()
        
        # ===== Товары в заказах =====
        order_item1 = models.OrderItem(
            order_id=order1.id,
            product_id=prod_washing.id,
            quantity=1,
            price=prod_washing.price
        )
        order_item2 = models.OrderItem(
            order_id=order1.id,
            product_id=prod_tv.id,
            quantity=2,
            price=prod_tv.price
        )
        order_item3 = models.OrderItem(
            order_id=order2.id,
            product_id=prod_laptop.id,
            quantity=1,
            price=prod_laptop.price
        )
        order_item4 = models.OrderItem(
            order_id=order3.id,
            product_id=prod_fridge_two.id,
            quantity=1,
            price=prod_fridge_two.price
        )
        
        db.add_all([order_item1, order_item2, order_item3, order_item4])
        db.commit()
        
        print("✓ БД успешно заполнена тестовыми данными:")
        print(f"  - Категорий: {db.query(models.Category).count()}")
        print(f"  - Товаров: {db.query(models.Product).count()}")
        print(f"  - Клиентов: {db.query(models.Client).count()}")
        print(f"  - Заказов: {db.query(models.Order).count()}")
        print(f"  - Позиций в заказах: {db.query(models.OrderItem).count()}")
        
    except Exception as e:
        print(f"✗ Ошибка при заполнении БД: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
