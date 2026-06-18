from sqlalchemy import (
    Column,
    BigInteger,
    String,
    Numeric,
    Date,
    ForeignKey,
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Customer(Base):
    __tablename__ = "customers"

    id = Column(
        BigInteger,
        primary_key=True
    )

    name = Column(
        String(255),
        nullable=False
    )

    email = Column(
        String(255),
        unique=True,
        nullable=False
    )

    created_at = Column(Date)


class Order(Base):
    __tablename__ = "orders"

    id = Column(
        BigInteger,
        primary_key=True
    )

    customer_id = Column(
        BigInteger,
        ForeignKey("customers.id")
    )

    amount = Column(
        Numeric(10, 2),
        nullable=False
    )

    status = Column(
        String(20),
        nullable=False
    )

    created_at = Column(Date)


class Refund(Base):
    __tablename__ = "refunds"

    id = Column(
        BigInteger,
        primary_key=True
    )

    order_id = Column(
        BigInteger,
        ForeignKey("orders.id")
    )

    refund_amount = Column(
        Numeric(10, 2),
        nullable=False
    )

    reason = Column(
        String(255)
    )

    created_at = Column(Date)