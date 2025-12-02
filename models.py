from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Categories(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    slug = Column(String, primary_key=False )
    icon = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Events(Base):
    __tablename__ = 'events'
    id = Column(Integer, primary_key=True, autoincrement=True )
    organizer_id = Column(Integer, primary_key=False )
    category_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    start_date = Column(DateTime, primary_key=False )
    location_type = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class TicketTypes(Base):
    __tablename__ = 'ticket_types'
    id = Column(Integer, primary_key=True, autoincrement=True )
    event_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    quantity_available = Column(Integer, primary_key=False )
    quantity_sold = Column(Integer, primary_key=False )
    sales_end = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Registrations(Base):
    __tablename__ = 'registrations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    event_id = Column(Integer, primary_key=False )
    ticket_type_id = Column(Integer, primary_key=False )
    amount_paid = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    qr_code_data = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Payouts(Base):
    __tablename__ = 'payouts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    organizer_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    processor_fee = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    external_id = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Comments(Base):
    __tablename__ = 'comments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    event_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    content = Column(String, primary_key=False )
    parent_id = Column(Integer, primary_key=False )
    is_moderated = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


