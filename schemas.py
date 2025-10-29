from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Members(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    membership_status: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadMembers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    membership_status: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Authors(BaseModel):
    full_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadAuthors(BaseModel):
    full_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Genres(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadGenres(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Books(BaseModel):
    isbn: Optional[str]=None
    title: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    shelf_location: Optional[str]=None
    description: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadBooks(BaseModel):
    isbn: Optional[str]=None
    title: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    shelf_location: Optional[str]=None
    description: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class BookAuthors(BaseModel):
    book_id: int
    author_id: int
    created_at: Optional[Any]=None


class ReadBookAuthors(BaseModel):
    book_id: int
    author_id: int
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Loans(BaseModel):
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    loan_date: Optional[Any]=None
    due_date: Optional[Any]=None
    return_date: Optional[Any]=None
    fine_amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLoans(BaseModel):
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    loan_date: Optional[Any]=None
    due_date: Optional[Any]=None
    return_date: Optional[Any]=None
    fine_amount: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    reservation_date: Optional[Any]=None
    expiry_date: Optional[Any]=None
    fulfillment_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadReservations(BaseModel):
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    reservation_date: Optional[Any]=None
    expiry_date: Optional[Any]=None
    fulfillment_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMembers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    membership_status: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutGenresId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuthorsId(BaseModel):
    id: Optional[int]=None
    full_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBooks(BaseModel):
    isbn: Optional[str]=None
    title: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    shelf_location: Optional[str]=None
    description: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBooksId(BaseModel):
    id: Optional[int]=None
    isbn: Optional[str]=None
    title: Optional[str]=None
    publication_year: Optional[int]=None
    publisher: Optional[str]=None
    genre_id: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    shelf_location: Optional[str]=None
    description: Optional[str]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    reservation_date: Optional[str]=None
    expiry_date: Optional[str]=None
    fulfillment_date: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: Optional[int]=None
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    reservation_date: Optional[str]=None
    expiry_date: Optional[str]=None
    fulfillment_date: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoansId(BaseModel):
    id: Optional[int]=None
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    loan_date: Optional[str]=None
    due_date: Optional[str]=None
    return_date: Optional[str]=None
    fine_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookAuthorsBookId(BaseModel):
    book_id: Optional[int]=None
    author_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostGenres(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMembersId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    membership_status: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoans(BaseModel):
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    loan_date: Optional[str]=None
    due_date: Optional[str]=None
    return_date: Optional[str]=None
    fine_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAuthors(BaseModel):
    full_name: Optional[str]=None
    bio: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookAuthors(BaseModel):
    book_id: Optional[int]=None
    author_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

