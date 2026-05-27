from sqlalchemy.orm import Session
from datetime import date, timedelta

from models import Contact
from schemas import ContactCreate


def create_contact(db: Session, contact: ContactCreate):
    db_contact = Contact(**contact.dict())

    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)

    return db_contact


def get_contacts(
        db: Session,
        first_name: str = None,
        last_name: str = None,
        email: str = None
):
    query = db.query(Contact)

    if first_name:
        query = query.filter(Contact.first_name.ilike(f"%{first_name}%"))

    if last_name:
        query = query.filter(Contact.last_name.ilike(f"%{last_name}%"))

    if email:
        query = query.filter(Contact.email.ilike(f"%{email}%"))

    return query.all()


def get_contact(db: Session, contact_id: int):
    return db.query(Contact).filter(Contact.id == contact_id).first()


def update_contact(
        db: Session,
        contact_id: int,
        contact_data: ContactCreate
):
    contact = get_contact(db, contact_id)

    if contact:
        for key, value in contact_data.dict().items():
            setattr(contact, key, value)

        db.commit()
        db.refresh(contact)

    return contact


def delete_contact(db: Session, contact_id: int):
    contact = get_contact(db, contact_id)

    if contact:
        db.delete(contact)
        db.commit()

    return contact


def get_upcoming_birthdays(db: Session):
    today = date.today()
    next_week = today + timedelta(days=7)

    contacts = db.query(Contact).all()

    result = []

    for contact in contacts:
        birthday_this_year = contact.birthday.replace(year=today.year)

        if today <= birthday_this_year <= next_week:
            result.append(contact)

    return result
