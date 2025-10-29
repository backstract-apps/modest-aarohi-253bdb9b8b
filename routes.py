from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/members/')
async def post_members(raw_data: schemas.PostMembers, db: Session = Depends(get_db)):
    try:
        return await service.post_members(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loans/id/')
async def get_loans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_loans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loans/')
async def get_loans(db: Session = Depends(get_db)):
    try:
        return await service.get_loans(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/genres/')
async def get_genres(db: Session = Depends(get_db)):
    try:
        return await service.get_genres(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/genres/id/')
async def put_genres_id(raw_data: schemas.PutGenresId, db: Session = Depends(get_db)):
    try:
        return await service.put_genres_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/genres/id/')
async def delete_genres_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_genres_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/authors/')
async def get_authors(db: Session = Depends(get_db)):
    try:
        return await service.get_authors(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/authors/id/')
async def put_authors_id(raw_data: schemas.PutAuthorsId, db: Session = Depends(get_db)):
    try:
        return await service.put_authors_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/authors/id/')
async def delete_authors_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_authors_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/members/')
async def get_members(db: Session = Depends(get_db)):
    try:
        return await service.get_members(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/members/id/')
async def get_members_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_members_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/members/id/')
async def delete_members_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_members_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/books/')
async def get_books(db: Session = Depends(get_db)):
    try:
        return await service.get_books(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/books/')
async def post_books(raw_data: schemas.PostBooks, db: Session = Depends(get_db)):
    try:
        return await service.post_books(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/books/id/')
async def put_books_id(raw_data: schemas.PutBooksId, db: Session = Depends(get_db)):
    try:
        return await service.put_books_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/books/id/')
async def delete_books_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_books_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/reservations/')
async def post_reservations(raw_data: schemas.PostReservations, db: Session = Depends(get_db)):
    try:
        return await service.post_reservations(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/reservations/id/')
async def put_reservations_id(raw_data: schemas.PutReservationsId, db: Session = Depends(get_db)):
    try:
        return await service.put_reservations_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/loans/id/')
async def put_loans_id(raw_data: schemas.PutLoansId, db: Session = Depends(get_db)):
    try:
        return await service.put_loans_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/reservations/id/')
async def delete_reservations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_reservations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/book_authors/')
async def get_book_authors(db: Session = Depends(get_db)):
    try:
        return await service.get_book_authors(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/book_authors/book_id/')
async def put_book_authors_book_id(raw_data: schemas.PutBookAuthorsBookId, db: Session = Depends(get_db)):
    try:
        return await service.put_book_authors_book_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/book_authors/book_id/')
async def delete_book_authors_book_id(book_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_book_authors_book_id(db, book_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/genres/id/')
async def get_genres_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_genres_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/genres/')
async def post_genres(raw_data: schemas.PostGenres, db: Session = Depends(get_db)):
    try:
        return await service.post_genres(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/authors/id/')
async def get_authors_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_authors_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reservations/')
async def get_reservations(db: Session = Depends(get_db)):
    try:
        return await service.get_reservations(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reservations/id/')
async def get_reservations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_reservations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/members/id/')
async def put_members_id(raw_data: schemas.PutMembersId, db: Session = Depends(get_db)):
    try:
        return await service.put_members_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/loans/id/')
async def delete_loans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_loans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/books/id/')
async def get_books_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_books_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/loans/')
async def post_loans(raw_data: schemas.PostLoans, db: Session = Depends(get_db)):
    try:
        return await service.post_loans(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/authors/')
async def post_authors(raw_data: schemas.PostAuthors, db: Session = Depends(get_db)):
    try:
        return await service.post_authors(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/book_authors/book_id/')
async def get_book_authors_book_id(book_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_book_authors_book_id(db, book_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/book_authors/')
async def post_book_authors(raw_data: schemas.PostBookAuthors, db: Session = Depends(get_db)):
    try:
        return await service.post_book_authors(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

