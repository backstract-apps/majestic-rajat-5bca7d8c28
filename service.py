from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_registrations_id(db: Session, id: int):

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))

    registrations_one = query.first()

    registrations_one = (
        (
            registrations_one.to_dict()
            if hasattr(registrations_one, "to_dict")
            else vars(registrations_one)
        )
        if registrations_one
        else registrations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_one": registrations_one},
    }
    return res


async def get_payouts_id(db: Session, id: int):

    query = db.query(models.Payouts)
    query = query.filter(and_(models.Payouts.id == id))

    payouts_one = query.first()

    payouts_one = (
        (
            payouts_one.to_dict()
            if hasattr(payouts_one, "to_dict")
            else vars(payouts_one)
        )
        if payouts_one
        else payouts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payouts_one": payouts_one},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    event_id: int = raw_data.event_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    parent_id: int = raw_data.parent_id
    is_moderated: int = raw_data.is_moderated
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "content": content,
        "user_id": user_id,
        "event_id": event_id,
        "parent_id": parent_id,
        "created_at": created_at,
        "is_moderated": is_moderated,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def get_events(db: Session):

    query = db.query(models.Events)

    events_all = query.all()
    events_all = (
        [new_data.to_dict() for new_data in events_all] if events_all else events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_all": events_all},
    }
    return res


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def get_ticket_types_id(db: Session, id: int):

    query = db.query(models.TicketTypes)
    query = query.filter(and_(models.TicketTypes.id == id))

    ticket_types_one = query.first()

    ticket_types_one = (
        (
            ticket_types_one.to_dict()
            if hasattr(ticket_types_one, "to_dict")
            else vars(ticket_types_one)
        )
        if ticket_types_one
        else ticket_types_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_one": ticket_types_one},
    }
    return res


async def post_ticket_types(db: Session, raw_data: schemas.PostTicketTypes):
    event_id: int = raw_data.event_id
    name: str = raw_data.name
    price: float = raw_data.price
    quantity_available: int = raw_data.quantity_available
    quantity_sold: int = raw_data.quantity_sold
    sales_end: str = raw_data.sales_end
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "price": price,
        "event_id": event_id,
        "sales_end": sales_end,
        "created_at": created_at,
        "quantity_sold": quantity_sold,
        "quantity_available": quantity_available,
    }
    new_ticket_types = models.TicketTypes(**record_to_be_added)
    db.add(new_ticket_types)
    db.commit()
    db.refresh(new_ticket_types)
    ticket_types_inserted_record = new_ticket_types.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_inserted_record": ticket_types_inserted_record},
    }
    return res


async def put_ticket_types_id(db: Session, raw_data: schemas.PutTicketTypesId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    name: str = raw_data.name
    price: float = raw_data.price
    quantity_available: int = raw_data.quantity_available
    quantity_sold: int = raw_data.quantity_sold
    sales_end: str = raw_data.sales_end
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TicketTypes)
    query = query.filter(and_(models.TicketTypes.id == id))
    ticket_types_edited_record = query.first()

    if ticket_types_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "event_id": event_id,
            "sales_end": sales_end,
            "created_at": created_at,
            "quantity_sold": quantity_sold,
            "quantity_available": quantity_available,
        }.items():
            setattr(ticket_types_edited_record, key, value)

        db.commit()
        db.refresh(ticket_types_edited_record)

        ticket_types_edited_record = (
            ticket_types_edited_record.to_dict()
            if hasattr(ticket_types_edited_record, "to_dict")
            else vars(ticket_types_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_edited_record": ticket_types_edited_record},
    }
    return res


async def delete_ticket_types_id(db: Session, id: int):

    query = db.query(models.TicketTypes)
    query = query.filter(and_(models.TicketTypes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ticket_types_deleted = record_to_delete.to_dict()
    else:
        ticket_types_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_deleted": ticket_types_deleted},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def post_registrations(db: Session, raw_data: schemas.PostRegistrations):
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    ticket_type_id: int = raw_data.ticket_type_id
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status
    qr_code_data: str = raw_data.qr_code_data
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "event_id": event_id,
        "created_at": created_at,
        "amount_paid": amount_paid,
        "qr_code_data": qr_code_data,
        "ticket_type_id": ticket_type_id,
    }
    new_registrations = models.Registrations(**record_to_be_added)
    db.add(new_registrations)
    db.commit()
    db.refresh(new_registrations)
    registrations_inserted_record = new_registrations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_inserted_record": registrations_inserted_record},
    }
    return res


async def put_registrations_id(db: Session, raw_data: schemas.PutRegistrationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    event_id: int = raw_data.event_id
    ticket_type_id: int = raw_data.ticket_type_id
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status
    qr_code_data: str = raw_data.qr_code_data
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))
    registrations_edited_record = query.first()

    if registrations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "event_id": event_id,
            "created_at": created_at,
            "amount_paid": amount_paid,
            "qr_code_data": qr_code_data,
            "ticket_type_id": ticket_type_id,
        }.items():
            setattr(registrations_edited_record, key, value)

        db.commit()
        db.refresh(registrations_edited_record)

        registrations_edited_record = (
            registrations_edited_record.to_dict()
            if hasattr(registrations_edited_record, "to_dict")
            else vars(registrations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_edited_record": registrations_edited_record},
    }
    return res


async def delete_registrations_id(db: Session, id: int):

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        registrations_deleted = record_to_delete.to_dict()
    else:
        registrations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_deleted": registrations_deleted},
    }
    return res


async def post_events(db: Session, raw_data: schemas.PostEvents):
    organizer_id: int = raw_data.organizer_id
    category_id: int = raw_data.category_id
    title: str = raw_data.title
    description: str = raw_data.description
    start_date: str = convert_to_datetime(raw_data.start_date)
    location_type: str = raw_data.location_type
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "created_at": created_at,
        "start_date": start_date,
        "category_id": category_id,
        "description": description,
        "organizer_id": organizer_id,
        "location_type": location_type,
    }
    new_events = models.Events(**record_to_be_added)
    db.add(new_events)
    db.commit()
    db.refresh(new_events)
    events_inserted_record = new_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_inserted_record": events_inserted_record},
    }
    return res


async def put_events_id(db: Session, raw_data: schemas.PutEventsId):
    id: int = raw_data.id
    organizer_id: int = raw_data.organizer_id
    category_id: int = raw_data.category_id
    title: str = raw_data.title
    description: str = raw_data.description
    start_date: str = convert_to_datetime(raw_data.start_date)
    location_type: str = raw_data.location_type
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))
    events_edited_record = query.first()

    if events_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "created_at": created_at,
            "start_date": start_date,
            "category_id": category_id,
            "description": description,
            "organizer_id": organizer_id,
            "location_type": location_type,
        }.items():
            setattr(events_edited_record, key, value)

        db.commit()
        db.refresh(events_edited_record)

        events_edited_record = (
            events_edited_record.to_dict()
            if hasattr(events_edited_record, "to_dict")
            else vars(events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_edited_record": events_edited_record},
    }
    return res


async def delete_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        events_deleted = record_to_delete.to_dict()
    else:
        events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_deleted": events_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    avatar_url: str = raw_data.avatar_url
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_payouts_id(db: Session, raw_data: schemas.PutPayoutsId):
    id: int = raw_data.id
    organizer_id: int = raw_data.organizer_id
    amount: float = raw_data.amount
    processor_fee: float = raw_data.processor_fee
    status: str = raw_data.status
    external_id: str = raw_data.external_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Payouts)
    query = query.filter(and_(models.Payouts.id == id))
    payouts_edited_record = query.first()

    if payouts_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "created_at": created_at,
            "external_id": external_id,
            "organizer_id": organizer_id,
            "processor_fee": processor_fee,
        }.items():
            setattr(payouts_edited_record, key, value)

        db.commit()
        db.refresh(payouts_edited_record)

        payouts_edited_record = (
            payouts_edited_record.to_dict()
            if hasattr(payouts_edited_record, "to_dict")
            else vars(payouts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payouts_edited_record": payouts_edited_record},
    }
    return res


async def put_categories_id(db: Session, raw_data: schemas.PutCategoriesId):
    id: int = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    icon: str = raw_data.icon
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "icon": icon,
            "name": name,
            "slug": slug,
            "created_at": created_at,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()
        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_payouts_id(db: Session, id: int):

    query = db.query(models.Payouts)
    query = query.filter(and_(models.Payouts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payouts_deleted = record_to_delete.to_dict()
    else:
        payouts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payouts_deleted": payouts_deleted},
    }
    return res


async def get_registrations(db: Session):

    query = db.query(models.Registrations)

    registrations_all = query.all()
    registrations_all = (
        [new_data.to_dict() for new_data in registrations_all]
        if registrations_all
        else registrations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_all": registrations_all},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    name: str = raw_data.name
    slug: str = raw_data.slug
    icon: str = raw_data.icon
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "icon": icon,
        "name": name,
        "slug": slug,
        "created_at": created_at,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    parent_id: int = raw_data.parent_id
    is_moderated: int = raw_data.is_moderated
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "user_id": user_id,
            "event_id": event_id,
            "parent_id": parent_id,
            "created_at": created_at,
            "is_moderated": is_moderated,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def post_payouts(db: Session, raw_data: schemas.PostPayouts):
    organizer_id: int = raw_data.organizer_id
    amount: float = raw_data.amount
    processor_fee: float = raw_data.processor_fee
    status: str = raw_data.status
    external_id: str = raw_data.external_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "created_at": created_at,
        "external_id": external_id,
        "organizer_id": organizer_id,
        "processor_fee": processor_fee,
    }
    new_payouts = models.Payouts(**record_to_be_added)
    db.add(new_payouts)
    db.commit()
    db.refresh(new_payouts)
    payouts_inserted_record = new_payouts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payouts_inserted_record": payouts_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    avatar_url: str = raw_data.avatar_url
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_payouts(db: Session):

    query = db.query(models.Payouts)

    payouts_all = query.all()
    payouts_all = (
        [new_data.to_dict() for new_data in payouts_all] if payouts_all else payouts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payouts_all": payouts_all},
    }
    return res


async def get_ticket_types(db: Session):

    query = db.query(models.TicketTypes)

    ticket_types_all = query.all()
    ticket_types_all = (
        [new_data.to_dict() for new_data in ticket_types_all]
        if ticket_types_all
        else ticket_types_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ticket_types_all": ticket_types_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    events_one = query.first()

    events_one = (
        (events_one.to_dict() if hasattr(events_one, "to_dict") else vars(events_one))
        if events_one
        else events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_one": events_one},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res
