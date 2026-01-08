from pydantic import BaseModel, EmailStr
from datetime import date
from enum import Enum
from typing import Optional

class BookingStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

class AdminBookingUpdate(BaseModel):
    status: BookingStatus
    notes: Optional[str] = ""

class AdminBookingResponse(BaseModel):
    id: str
    customer_name: str
    email: EmailStr
    adventure_type: str
    booking_date: date
    status: BookingStatus
    created_at: date
    notes: str = ""