# Add these functions to your existing booking_service.py

async def get_all_bookings():
    """Get ALL bookings for admin panel"""
    from app.core.database import booking_collection
    
    cursor = booking_collection.find()
    bookings = await cursor.to_list(length=None)
    return bookings

async def update_booking_status(booking_id: str, status: str, notes: str = ""):
    """Update booking status and notes"""
    from app.core.database import booking_collection
    from bson import ObjectId
    
    result = await booking_collection.find_one_and_update(
        {"_id": ObjectId(booking_id)},
        {"$set": {"status": status, "notes": notes}},
        return_document=True
    )
    return result

async def delete_booking(booking_id: str):
    """Delete a booking permanently"""
    from app.core.database import booking_collection
    from bson import ObjectId
    
    result = await booking_collection.delete_one(
        {"_id": ObjectId(booking_id)}
    )
    return result.deleted_count > 0