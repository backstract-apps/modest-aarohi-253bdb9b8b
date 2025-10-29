from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_members(db: Session, raw_data: schemas.PostMembers):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    membership_status: str = raw_data.membership_status
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "address": address,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "phone_number": phone_number,
        "membership_status": membership_status,
    }
    new_members = models.Members(**record_to_be_added)
    db.add(new_members)
    db.commit()
    db.refresh(new_members)
    members_inserted_record = new_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"members_inserted_record": members_inserted_record},
    }
    return res


async def get_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    loans_one = query.first()

    loans_one = (
        (loans_one.to_dict() if hasattr(loans_one, "to_dict") else vars(loans_one))
        if loans_one
        else loans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_one": loans_one},
    }
    return res


async def get_loans(db: Session):

    query = db.query(models.Loans)

    loans_all = query.all()
    loans_all = (
        [new_data.to_dict() for new_data in loans_all] if loans_all else loans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_all": loans_all},
    }
    return res


async def get_genres(db: Session):

    query = db.query(models.Genres)

    genres_all = query.all()
    genres_all = (
        [new_data.to_dict() for new_data in genres_all] if genres_all else genres_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_all": genres_all},
    }
    return res


async def put_genres_id(db: Session, raw_data: schemas.PutGenresId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Genres)
    query = query.filter(and_(models.Genres.id == id))
    genres_edited_record = query.first()

    if genres_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(genres_edited_record, key, value)

        db.commit()
        db.refresh(genres_edited_record)

        genres_edited_record = (
            genres_edited_record.to_dict()
            if hasattr(genres_edited_record, "to_dict")
            else vars(genres_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_edited_record": genres_edited_record},
    }
    return res


async def delete_genres_id(db: Session, id: int):

    query = db.query(models.Genres)
    query = query.filter(and_(models.Genres.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        genres_deleted = record_to_delete.to_dict()
    else:
        genres_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_deleted": genres_deleted},
    }
    return res


async def get_authors(db: Session):

    query = db.query(models.Authors)

    authors_all = query.all()
    authors_all = (
        [new_data.to_dict() for new_data in authors_all] if authors_all else authors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"authors_all": authors_all},
    }
    return res


async def put_authors_id(db: Session, raw_data: schemas.PutAuthorsId):
    id: int = raw_data.id
    full_name: str = raw_data.full_name
    bio: str = raw_data.bio
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Authors)
    query = query.filter(and_(models.Authors.id == id))
    authors_edited_record = query.first()

    if authors_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(authors_edited_record, key, value)

        db.commit()
        db.refresh(authors_edited_record)

        authors_edited_record = (
            authors_edited_record.to_dict()
            if hasattr(authors_edited_record, "to_dict")
            else vars(authors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"authors_edited_record": authors_edited_record},
    }
    return res


async def delete_authors_id(db: Session, id: int):

    query = db.query(models.Authors)
    query = query.filter(and_(models.Authors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        authors_deleted = record_to_delete.to_dict()
    else:
        authors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"authors_deleted": authors_deleted},
    }
    return res


async def get_members(db: Session):

    query = db.query(models.Members)

    members_all = query.all()
    members_all = (
        [new_data.to_dict() for new_data in members_all] if members_all else members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"members_all": members_all},
    }
    return res


async def get_members_id(db: Session, id: int):

    query = db.query(models.Members)
    query = query.filter(and_(models.Members.id == id))

    members_one = query.first()

    members_one = (
        (
            members_one.to_dict()
            if hasattr(members_one, "to_dict")
            else vars(members_one)
        )
        if members_one
        else members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"members_one": members_one},
    }
    return res


async def delete_members_id(db: Session, id: int):

    query = db.query(models.Members)
    query = query.filter(and_(models.Members.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        members_deleted = record_to_delete.to_dict()
    else:
        members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"members_deleted": members_deleted},
    }
    return res


async def get_books(db: Session):

    query = db.query(models.Books)

    books_all = query.all()
    books_all = (
        [new_data.to_dict() for new_data in books_all] if books_all else books_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_all": books_all},
    }
    return res


async def post_books(db: Session, raw_data: schemas.PostBooks):
    isbn: str = raw_data.isbn
    title: str = raw_data.title
    publication_year: int = raw_data.publication_year
    publisher: str = raw_data.publisher
    genre_id: int = raw_data.genre_id
    total_copies: int = raw_data.total_copies
    available_copies: int = raw_data.available_copies
    shelf_location: str = raw_data.shelf_location
    description: str = raw_data.description
    is_archived: int = raw_data.is_archived
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "isbn": isbn,
        "title": title,
        "genre_id": genre_id,
        "publisher": publisher,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "is_archived": is_archived,
        "total_copies": total_copies,
        "shelf_location": shelf_location,
        "available_copies": available_copies,
        "publication_year": publication_year,
    }
    new_books = models.Books(**record_to_be_added)
    db.add(new_books)
    db.commit()
    db.refresh(new_books)
    books_inserted_record = new_books.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_inserted_record": books_inserted_record},
    }
    return res


async def put_books_id(db: Session, raw_data: schemas.PutBooksId):
    id: int = raw_data.id
    isbn: str = raw_data.isbn
    title: str = raw_data.title
    publication_year: int = raw_data.publication_year
    publisher: str = raw_data.publisher
    genre_id: int = raw_data.genre_id
    total_copies: int = raw_data.total_copies
    available_copies: int = raw_data.available_copies
    shelf_location: str = raw_data.shelf_location
    description: str = raw_data.description
    is_archived: int = raw_data.is_archived
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))
    books_edited_record = query.first()

    if books_edited_record:
        for key, value in {
            "id": id,
            "isbn": isbn,
            "title": title,
            "genre_id": genre_id,
            "publisher": publisher,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "is_archived": is_archived,
            "total_copies": total_copies,
            "shelf_location": shelf_location,
            "available_copies": available_copies,
            "publication_year": publication_year,
        }.items():
            setattr(books_edited_record, key, value)

        db.commit()
        db.refresh(books_edited_record)

        books_edited_record = (
            books_edited_record.to_dict()
            if hasattr(books_edited_record, "to_dict")
            else vars(books_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_edited_record": books_edited_record},
    }
    return res


async def delete_books_id(db: Session, id: int):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        books_deleted = record_to_delete.to_dict()
    else:
        books_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_deleted": books_deleted},
    }
    return res


async def post_reservations(db: Session, raw_data: schemas.PostReservations):
    book_id: int = raw_data.book_id
    member_id: int = raw_data.member_id
    reservation_date: str = raw_data.reservation_date
    expiry_date: str = raw_data.expiry_date
    fulfillment_date: str = raw_data.fulfillment_date
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "status": status,
        "book_id": book_id,
        "member_id": member_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "expiry_date": expiry_date,
        "fulfillment_date": fulfillment_date,
        "reservation_date": reservation_date,
    }
    new_reservations = models.Reservations(**record_to_be_added)
    db.add(new_reservations)
    db.commit()
    db.refresh(new_reservations)
    reservations_inserted_record = new_reservations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_inserted_record": reservations_inserted_record},
    }
    return res


async def put_reservations_id(db: Session, raw_data: schemas.PutReservationsId):
    id: int = raw_data.id
    book_id: int = raw_data.book_id
    member_id: int = raw_data.member_id
    reservation_date: str = raw_data.reservation_date
    expiry_date: str = raw_data.expiry_date
    fulfillment_date: str = raw_data.fulfillment_date
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))
    reservations_edited_record = query.first()

    if reservations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "book_id": book_id,
            "member_id": member_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "expiry_date": expiry_date,
            "fulfillment_date": fulfillment_date,
            "reservation_date": reservation_date,
        }.items():
            setattr(reservations_edited_record, key, value)

        db.commit()
        db.refresh(reservations_edited_record)

        reservations_edited_record = (
            reservations_edited_record.to_dict()
            if hasattr(reservations_edited_record, "to_dict")
            else vars(reservations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_edited_record": reservations_edited_record},
    }
    return res


async def put_loans_id(db: Session, raw_data: schemas.PutLoansId):
    id: int = raw_data.id
    book_id: int = raw_data.book_id
    member_id: int = raw_data.member_id
    loan_date: str = raw_data.loan_date
    due_date: str = raw_data.due_date
    return_date: str = raw_data.return_date
    fine_amount: float = raw_data.fine_amount
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))
    loans_edited_record = query.first()

    if loans_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "book_id": book_id,
            "due_date": due_date,
            "loan_date": loan_date,
            "member_id": member_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "fine_amount": fine_amount,
            "return_date": return_date,
        }.items():
            setattr(loans_edited_record, key, value)

        db.commit()
        db.refresh(loans_edited_record)

        loans_edited_record = (
            loans_edited_record.to_dict()
            if hasattr(loans_edited_record, "to_dict")
            else vars(loans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_edited_record": loans_edited_record},
    }
    return res


async def delete_reservations_id(db: Session, id: int):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reservations_deleted = record_to_delete.to_dict()
    else:
        reservations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_deleted": reservations_deleted},
    }
    return res


async def get_book_authors(db: Session):

    query = db.query(models.BookAuthors)

    book_authors_all = query.all()
    book_authors_all = (
        [new_data.to_dict() for new_data in book_authors_all]
        if book_authors_all
        else book_authors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"book_authors_all": book_authors_all},
    }
    return res


async def put_book_authors_book_id(db: Session, raw_data: schemas.PutBookAuthorsBookId):
    book_id: int = raw_data.book_id
    author_id: int = raw_data.author_id
    created_at: str = raw_data.created_at

    query = db.query(models.BookAuthors)
    query = query.filter(and_(models.BookAuthors.book_id == book_id))
    book_authors_edited_record = query.first()

    if book_authors_edited_record:
        for key, value in {
            "book_id": book_id,
            "author_id": author_id,
            "created_at": created_at,
        }.items():
            setattr(book_authors_edited_record, key, value)

        db.commit()
        db.refresh(book_authors_edited_record)

        book_authors_edited_record = (
            book_authors_edited_record.to_dict()
            if hasattr(book_authors_edited_record, "to_dict")
            else vars(book_authors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"book_authors_edited_record": book_authors_edited_record},
    }
    return res


async def delete_book_authors_book_id(db: Session, book_id: int):

    query = db.query(models.BookAuthors)
    query = query.filter(and_(models.BookAuthors.book_id == book_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        book_authors_deleted = record_to_delete.to_dict()
    else:
        book_authors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"book_authors_deleted": book_authors_deleted},
    }
    return res


async def get_genres_id(db: Session, id: int):

    query = db.query(models.Genres)
    query = query.filter(and_(models.Genres.id == id))

    genres_one = query.first()

    genres_one = (
        (genres_one.to_dict() if hasattr(genres_one, "to_dict") else vars(genres_one))
        if genres_one
        else genres_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_one": genres_one},
    }
    return res


async def post_genres(db: Session, raw_data: schemas.PostGenres):
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_genres = models.Genres(**record_to_be_added)
    db.add(new_genres)
    db.commit()
    db.refresh(new_genres)
    genres_inserted_record = new_genres.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"genres_inserted_record": genres_inserted_record},
    }
    return res


async def get_authors_id(db: Session, id: int):

    query = db.query(models.Authors)
    query = query.filter(and_(models.Authors.id == id))

    authors_one = query.first()

    authors_one = (
        (
            authors_one.to_dict()
            if hasattr(authors_one, "to_dict")
            else vars(authors_one)
        )
        if authors_one
        else authors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"authors_one": authors_one},
    }
    return res


async def get_reservations(db: Session):

    query = db.query(models.Reservations)

    reservations_all = query.all()
    reservations_all = (
        [new_data.to_dict() for new_data in reservations_all]
        if reservations_all
        else reservations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_all": reservations_all},
    }
    return res


async def get_reservations_id(db: Session, id: int):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    reservations_one = query.first()

    reservations_one = (
        (
            reservations_one.to_dict()
            if hasattr(reservations_one, "to_dict")
            else vars(reservations_one)
        )
        if reservations_one
        else reservations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_one": reservations_one},
    }
    return res


async def put_members_id(db: Session, raw_data: schemas.PutMembersId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    membership_status: str = raw_data.membership_status
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Members)
    query = query.filter(and_(models.Members.id == id))
    members_edited_record = query.first()

    if members_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "address": address,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "phone_number": phone_number,
            "membership_status": membership_status,
        }.items():
            setattr(members_edited_record, key, value)

        db.commit()
        db.refresh(members_edited_record)

        members_edited_record = (
            members_edited_record.to_dict()
            if hasattr(members_edited_record, "to_dict")
            else vars(members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"members_edited_record": members_edited_record},
    }
    return res


async def delete_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loans_deleted = record_to_delete.to_dict()
    else:
        loans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_deleted": loans_deleted},
    }
    return res


async def get_books_id(db: Session, id: int):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    books_one = query.first()

    books_one = (
        (books_one.to_dict() if hasattr(books_one, "to_dict") else vars(books_one))
        if books_one
        else books_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_one": books_one},
    }
    return res


async def post_loans(db: Session, raw_data: schemas.PostLoans):
    book_id: int = raw_data.book_id
    member_id: int = raw_data.member_id
    loan_date: str = raw_data.loan_date
    due_date: str = raw_data.due_date
    return_date: str = raw_data.return_date
    fine_amount: float = raw_data.fine_amount
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "status": status,
        "book_id": book_id,
        "due_date": due_date,
        "loan_date": loan_date,
        "member_id": member_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "fine_amount": fine_amount,
        "return_date": return_date,
    }
    new_loans = models.Loans(**record_to_be_added)
    db.add(new_loans)
    db.commit()
    db.refresh(new_loans)
    loans_inserted_record = new_loans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_inserted_record": loans_inserted_record},
    }
    return res


async def post_authors(db: Session, raw_data: schemas.PostAuthors):
    full_name: str = raw_data.full_name
    bio: str = raw_data.bio
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "bio": bio,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_authors = models.Authors(**record_to_be_added)
    db.add(new_authors)
    db.commit()
    db.refresh(new_authors)
    authors_inserted_record = new_authors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"authors_inserted_record": authors_inserted_record},
    }
    return res


async def get_book_authors_book_id(db: Session, book_id: int):

    query = db.query(models.BookAuthors)
    query = query.filter(and_(models.BookAuthors.book_id == book_id))

    book_authors_one = query.first()

    book_authors_one = (
        (
            book_authors_one.to_dict()
            if hasattr(book_authors_one, "to_dict")
            else vars(book_authors_one)
        )
        if book_authors_one
        else book_authors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"book_authors_one": book_authors_one},
    }
    return res


async def post_book_authors(db: Session, raw_data: schemas.PostBookAuthors):
    book_id: int = raw_data.book_id
    author_id: int = raw_data.author_id
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "book_id": book_id,
        "author_id": author_id,
        "created_at": created_at,
    }
    new_book_authors = models.BookAuthors(**record_to_be_added)
    db.add(new_book_authors)
    db.commit()
    db.refresh(new_book_authors)
    book_authors_inserted_record = new_book_authors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"book_authors_inserted_record": book_authors_inserted_record},
    }
    return res
