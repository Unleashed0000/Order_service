from sqlalchemy.orm import Session
from sqlalchemy import select, and_
from . import models, schemas


def add_product_to_order(db: Session, order_id: int, item: schemas.OrderItemCreate):
    """Add product to order with proper transactional handling and row locking.

    The function locks the product row to avoid race conditions when
    decreasing stock. It runs inside a transaction so both the order item
    and product stock update are atomic.
    """
    with db.begin():
        order = db.scalar(select(models.Order).filter(models.Order.id == order_id))
        if not order:
            raise ValueError("Order not found")

        product = db.scalar(
            select(models.Product)
            .with_for_update()
            .filter(models.Product.id == item.product_id)
        )
        if not product:
            raise ValueError("Product not found")

        if product.quantity < item.quantity:
            raise ValueError(f"Insufficient product quantity. Available: {product.quantity}")

        existing_item = db.scalar(
            select(models.OrderItem).filter(
                and_(
                    models.OrderItem.order_id == order_id,
                    models.OrderItem.product_id == item.product_id,
                )
            )
        )

        if existing_item:
            existing_item.quantity += item.quantity
            product.quantity -= item.quantity
            db.add(existing_item)
            db.add(product)
            db.flush()
            db.refresh(existing_item)
            return existing_item
        else:
            db_item = models.OrderItem(
                order_id=order_id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=product.price,
            )
            db.add(db_item)
            product.quantity -= item.quantity
            db.add(product)
            db.flush()
            db.refresh(db_item)
            return db_item


def get_product(db: Session, product_id: int):
    return db.scalar(select(models.Product).filter(models.Product.id == product_id))
