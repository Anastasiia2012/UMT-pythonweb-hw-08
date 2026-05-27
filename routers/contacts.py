from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from schemas import (
    ContactCreate,
    ContactResponse,
    ContactUpdate
)

import crud

router = APIRouter(prefix="/contacts", tags=["Contacts"])


@router.post("/", response_model=ContactResponse)
def create_contact(
        contact: ContactCreate,
        db: Session = Depends(get_db)
):
    return crud.create_contact(db, contact)


@router.get("/", response_model=List[ContactResponse])
def get_contacts(
        first_name: str = None,
        last_name: str = None,
        email: str = None,
        db: Session = Depends(get_db)
):
    return crud.get_contacts(
        db,
        first_name,
        last_name,
        email
    )


@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(
        contact_id: int,
        db: Session = Depends(get_db)
):
    contact = crud.get_contact(db, contact_id)

    if not contact:
        raise HTTPException(
            status_code=404,
            detail="Contact not found"
        )

    return contact


@router.put("/{contact_id}", response_model=ContactResponse)
def update_contact(
        contact_id: int,
        contact: ContactUpdate,
        db: Session = Depends(get_db)
):
    updated_contact = crud.update_contact(
        db,
        contact_id,
        contact
    )

    if not updated_contact:
        raise HTTPException(
            status_code=404,
            detail="Contact not found"
        )

    return updated_contact


@router.delete("/{contact_id}")
def delete_contact(
        contact_id: int,
        db: Session = Depends(get_db)
):
    deleted_contact = crud.delete_contact(
        db,
        contact_id
    )

    if not deleted_contact:
        raise HTTPException(
            status_code=404,
            detail="Contact not found"
        )

    return {"message": "Contact deleted"}


@router.get("/birthdays/upcoming",
            response_model=List[ContactResponse])
def upcoming_birthdays(
        db: Session = Depends(get_db)
):
    return crud.get_upcoming_birthdays(db)
