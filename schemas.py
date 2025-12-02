from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    icon: Optional[str]=None
    created_at: Optional[Any]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    icon: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    organizer_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadEvents(BaseModel):
    organizer_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TicketTypes(BaseModel):
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[float]=None
    quantity_available: Optional[int]=None
    quantity_sold: Optional[int]=None
    sales_end: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadTicketTypes(BaseModel):
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[float]=None
    quantity_available: Optional[int]=None
    quantity_sold: Optional[int]=None
    sales_end: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Registrations(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None
    qr_code_data: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRegistrations(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None
    qr_code_data: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Payouts(BaseModel):
    organizer_id: Optional[int]=None
    amount: Optional[float]=None
    processor_fee: Optional[float]=None
    status: Optional[str]=None
    external_id: Optional[str]=None
    created_at: Optional[Any]=None


class ReadPayouts(BaseModel):
    organizer_id: Optional[int]=None
    amount: Optional[float]=None
    processor_fee: Optional[float]=None
    status: Optional[str]=None
    external_id: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    parent_id: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at: Optional[Any]=None


class ReadComments(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    parent_id: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostComments(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    parent_id: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTicketTypes(BaseModel):
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    quantity_available: Optional[int]=None
    quantity_sold: Optional[int]=None
    sales_end: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTicketTypesId(BaseModel):
    id: int = Field(...)
    event_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    quantity_available: Optional[int]=None
    quantity_sold: Optional[int]=None
    sales_end: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRegistrations(BaseModel):
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None
    qr_code_data: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRegistrationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    event_id: Optional[int]=None
    ticket_type_id: Optional[int]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None
    qr_code_data: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    organizer_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[str]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: int = Field(...)
    organizer_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[str]=None
    location_type: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPayoutsId(BaseModel):
    id: int = Field(...)
    organizer_id: Optional[int]=None
    amount: Optional[Any]=None
    processor_fee: Optional[Any]=None
    status: Optional[str]=None
    external_id: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    slug: Optional[str]=None
    icon: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    icon: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    parent_id: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayouts(BaseModel):
    organizer_id: Optional[int]=None
    amount: Optional[Any]=None
    processor_fee: Optional[Any]=None
    status: Optional[str]=None
    external_id: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    avatar_url: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for get_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPayoutsIdQueryParams(BaseModel):
    """Query parameter validation for get_payouts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTicketTypesIdQueryParams(BaseModel):
    """Query parameter validation for get_ticket_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTicketTypesIdQueryParams(BaseModel):
    """Query parameter validation for delete_ticket_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePayoutsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payouts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
