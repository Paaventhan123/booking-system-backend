from fastapi import APIRouter, HTTPException
from typing import List
from datetime import date

from app.schemas.booking import BookingCreate, BookingResponse
from app.schemas.admin import AdminBookingUpdate, AdminBookingResponse, BookingStatus

# Check what functions you have in booking_service
try:
    from app.services.booking_service import (
        create_booking,
        get_booking,
        get_all_bookings,
        update_booking_status,
        delete_booking
    )
    HAS_ADMIN_FUNCTIONS = True
except ImportError:
    # If admin functions don't exist, import only what you have
    from app.services.booking_service import create_booking, get_booking
    HAS_ADMIN_FUNCTIONS = False

router = APIRouter(
    prefix="/api/bookings",
    tags=["Bookings"]
)

# ========== EXISTING CUSTOMER ENDPOINTS ==========
@router.post("", response_model=BookingResponse, status_code=201)
async def create_booking_api(booking: BookingCreate):
    booking_id = await create_booking(booking)

    if not booking_id:
        raise HTTPException(
            status_code=400,
            detail="Booking already exists"
        )

    return {
        "id": booking_id,
        **booking.dict()
    }

@router.get("/{booking_id}", response_model=BookingResponse)
async def get_booking_api(booking_id: str):
    booking = await get_booking(booking_id)

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    booking["id"] = str(booking["_id"])
    booking.pop("_id")

    return booking

# ========== NEW ADMIN ENDPOINTS ==========

# 1. GET /api/admin/bookings
@router.get("/admin/bookings", response_model=List[AdminBookingResponse])
async def get_all_bookings_admin():
    """Get ALL bookings (Admin only)"""
    if not HAS_ADMIN_FUNCTIONS:
        raise HTTPException(
            status_code=501,
            detail="Admin functions not implemented yet"
        )
    
    bookings = await get_all_bookings()
    
    formatted_bookings = []
    for booking in bookings:
        if "_id" in booking:
            booking["id"] = str(booking.pop("_id"))
        
        # Ensure required fields
        booking.setdefault("status", "pending")
        booking.setdefault("notes", "")
        booking.setdefault("created_at", date.today())
        
        # Convert status to enum
        booking["status"] = BookingStatus(booking["status"])
        
        formatted_bookings.append(booking)
    
    return formatted_bookings

# 2. PUT /api/admin/bookings/{id}
@router.put("/admin/bookings/{booking_id}", response_model=AdminBookingResponse)
async def update_booking_admin(
    booking_id: str,
    update_data: AdminBookingUpdate
):
    """Update booking status (Admin only)"""
    if not HAS_ADMIN_FUNCTIONS:
        raise HTTPException(
            status_code=501,
            detail="Admin functions not implemented yet"
        )
    
    # Check if booking exists
    existing = await get_booking(booking_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    # Update booking
    updated = await update_booking_status(
        booking_id=booking_id,
        status=update_data.status.value,
        notes=update_data.notes or ""
    )
    
    if not updated:
        raise HTTPException(status_code=500, detail="Failed to update booking")
    
    updated["id"] = str(updated.pop("_id"))
    updated["status"] = update_data.status
    return updated

# 3. DELETE /api/admin/bookings/{id}
@router.delete("/admin/bookings/{booking_id}")
async def delete_booking_admin(booking_id: str):
    """Delete booking (Admin only)"""
    if not HAS_ADMIN_FUNCTIONS:
        raise HTTPException(
            status_code=501,
            detail="Admin functions not implemented yet"
        )
    
    # Check if booking exists
    existing = await get_booking(booking_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    success = await delete_booking(booking_id)
    if not success:
        raise HTTPException(status_code=500, detail="Failed to delete booking")
    
    return {"message": "Booking deleted successfully", "booking_id": booking_id}

    # ========== ADMIN ENDPOINTS ==========
@router.get("/admin/test")
async def admin_test():
    """Test if admin endpoints work"""
    return {"message": "✅ Admin endpoints are working!"}

@router.get("/admin/bookings", response_model=List[dict])
async def get_all_bookings_admin():
    """Get ALL bookings (Admin only)"""
    return []

@router.put("/admin/bookings/{booking_id}")
async def update_booking_admin(booking_id: str):
    """Update booking status (Admin only)"""
    return {"message": "Update endpoint", "booking_id": booking_id}

@router.delete("/admin/bookings/{booking_id}")
async def delete_booking_admin(booking_id: str):
    """Delete booking (Admin only)"""
    return {"message": "Delete endpoint", "booking_id": booking_id}