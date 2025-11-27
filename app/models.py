from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from .database import Base


class Category(Base):
	__tablename__ = "categories"

	id = Column(Integer, primary_key=True, index=True)
	name = Column(String(255), nullable=False)
	parent_id = Column(Integer, ForeignKey("categories.id"), nullable=True)
	path = Column(Text, nullable=True, index=True)
	depth = Column(Integer, nullable=False, default=0)

	parent = relationship("Category", remote_side=[id], back_populates="children")
	children = relationship("Category", back_populates="parent")
	products = relationship("Product", back_populates="category")


class Product(Base):
	__tablename__ = "products"

	id = Column(Integer, primary_key=True, index=True)
	name = Column(String(255), nullable=False)
	quantity = Column(Integer, nullable=False, default=0)
	price = Column(Numeric(10, 2), nullable=False)
	category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)

	category = relationship("Category", back_populates="products")


class Client(Base):
	__tablename__ = "clients"

	id = Column(Integer, primary_key=True, index=True)
	name = Column(String(255), nullable=False)
	address = Column(Text, nullable=True)

	orders = relationship("Order", back_populates="client")


class Order(Base):
	__tablename__ = "orders"

	id = Column(Integer, primary_key=True, index=True)
	client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
	created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

	client = relationship("Client", back_populates="orders")
	items = relationship("OrderItem", back_populates="order")


class OrderItem(Base):
	__tablename__ = "order_items"

	id = Column(Integer, primary_key=True, index=True)
	order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
	product_id = Column(Integer, ForeignKey("products.id"), nullable=False, index=True)
	quantity = Column(Integer, nullable=False)
	price = Column(Numeric(10, 2), nullable=False)

	order = relationship("Order", back_populates="items")
	product = relationship("Product")
