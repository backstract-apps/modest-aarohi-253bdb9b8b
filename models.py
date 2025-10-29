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




class Members(Base):
    __tablename__ = 'members'
    id = Column(Integer, primary_key=True, autoincrement=True )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    membership_status = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Authors(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True, autoincrement=True )
    full_name = Column(String, primary_key=False )
    bio = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Genres(Base):
    __tablename__ = 'genres'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Books(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True, autoincrement=True )
    isbn = Column(String, primary_key=False )
    title = Column(String, primary_key=False )
    publication_year = Column(Integer, primary_key=False )
    publisher = Column(String, primary_key=False )
    genre_id = Column(Integer, primary_key=False )
    total_copies = Column(Integer, primary_key=False )
    available_copies = Column(Integer, primary_key=False )
    shelf_location = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_archived = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class BookAuthors(Base):
    __tablename__ = 'book_authors'
    book_id = Column(Integer, primary_key=True )
    author_id = Column(Integer, primary_key=True )
    created_at = Column(String, primary_key=False )


class Loans(Base):
    __tablename__ = 'loans'
    id = Column(Integer, primary_key=True, autoincrement=True )
    book_id = Column(Integer, primary_key=False )
    member_id = Column(Integer, primary_key=False )
    loan_date = Column(String, primary_key=False )
    due_date = Column(String, primary_key=False )
    return_date = Column(String, primary_key=False )
    fine_amount = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Reservations(Base):
    __tablename__ = 'reservations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    book_id = Column(Integer, primary_key=False )
    member_id = Column(Integer, primary_key=False )
    reservation_date = Column(String, primary_key=False )
    expiry_date = Column(String, primary_key=False )
    fulfillment_date = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


