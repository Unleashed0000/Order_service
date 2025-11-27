from app import models


# ============= Tests for GET /products/{product_id} =============

def test_get_product_success(test_db_session, test_client):
    """Test getting a product by ID returns 200 with product data."""
    SessionLocal = test_db_session
    db = SessionLocal()
    category = models.Category(name="Test Category", parent_id=None, path="1", depth=0)
    db.add(category)
    db.flush()
    
    product = models.Product(
        name="Test Product",
        quantity=10,
        price=100.00,
        category_id=category.id
    )
    db.add(product)
    db.commit()
    product_id = product.id
    db.close()
    
    response = test_client.get(f"/products/{product_id}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == product_id
    assert data["name"] == "Test Product"
    assert data["quantity"] == 10
    assert float(data["price"]) == 100.00


def test_get_product_not_found(test_client):
    """Test getting nonexistent product returns 404."""
    response = test_client.get("/products/999")
    
    assert response.status_code == 404
    assert "Product not found" in response.json()["detail"]


# ============= Tests for POST /orders/{order_id}/items/ =============

def test_add_product_to_order_success(test_db_session, test_client):
    """Test adding product to order returns 200 with order item data."""
    SessionLocal = test_db_session
    db = SessionLocal()
    client_obj = models.Client(name="Test Client", address="Test Address")
    db.add(client_obj)
    db.flush()
    
    order = models.Order(client_id=client_obj.id)
    db.add(order)
    db.flush()
    
    category = models.Category(name="Test Category", parent_id=None, path="1", depth=0)
    db.add(category)
    db.flush()
    
    product = models.Product(
        name="Test Product",
        quantity=10,
        price=100.00,
        category_id=category.id
    )
    db.add(product)
    db.commit()
    
    order_id = order.id
    product_id = product.id
    db.close()
    
    response = test_client.post(
        f"/orders/{order_id}/items/",
        json={"product_id": product_id, "quantity": 2}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["order_id"] == order_id
    assert data["product_id"] == product_id
    assert data["quantity"] == 2
    assert float(data["price"]) == 100.00


def test_add_product_to_order_insufficient_stock(test_db_session, test_client):
    """Test adding more items than available stock returns 400."""
    SessionLocal = test_db_session
    db = SessionLocal()
    client_obj = models.Client(name="Test Client", address="Test Address")
    db.add(client_obj)
    db.flush()
    
    order = models.Order(client_id=client_obj.id)
    db.add(order)
    db.flush()
    
    category = models.Category(name="Test Category", parent_id=None, path="1", depth=0)
    db.add(category)
    db.flush()
    
    product = models.Product(
        name="Test Product",
        quantity=2,
        price=100.00,
        category_id=category.id
    )
    db.add(product)
    db.commit()
    
    order_id = order.id
    product_id = product.id
    db.close()
    
    response = test_client.post(
        f"/orders/{order_id}/items/",
        json={"product_id": product_id, "quantity": 5}
    )
    
    assert response.status_code == 400
    assert "Insufficient product quantity" in response.json()["detail"]


def test_add_product_to_nonexistent_order(test_db_session, test_client):
    """Test adding product to nonexistent order returns 400."""
    SessionLocal = test_db_session
    db = SessionLocal()
    category = models.Category(name="Test Category", parent_id=None, path="1", depth=0)
    db.add(category)
    db.flush()
    
    product = models.Product(
        name="Test Product",
        quantity=10,
        price=100.00,
        category_id=category.id
    )
    db.add(product)
    db.commit()
    
    product_id = product.id
    db.close()
    
    response = test_client.post(
        "/orders/999/items/",
        json={"product_id": product_id, "quantity": 1}
    )
    
    assert response.status_code == 400
    assert "Order not found" in response.json()["detail"]
