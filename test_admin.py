import requests

BASE_URL = "http://localhost:8000/api"

print("Testing Admin APIs...")

# 1. Test GET /api/admin/bookings
print("\n1. Testing GET /api/admin/bookings")
try:
    response = requests.get(f"{BASE_URL}/admin/bookings")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# 2. First create a booking to test with
print("\n2. Creating test booking...")
try:
    booking_data = {
        "customer_name": "Admin Test",
        "email": "admin_test@example.com",
        "adventure_type": "Mountain Climbing",
        "booking_date": "2024-01-25"
    }
    response = requests.post(f"{BASE_URL}/bookings", json=booking_data)
    
    if response.status_code == 201:
        booking = response.json()
        booking_id = booking["id"]
        print(f"   ✅ Created booking ID: {booking_id}")
    else:
        print(f"   ❌ Failed: {response.text}")
        booking_id = None
except Exception as e:
    print(f"   ❌ Error: {e}")
    booking_id = None

# 3. Test PUT /api/admin/bookings/{id}
if booking_id:
    print(f"\n3. Testing PUT /api/admin/bookings/{booking_id}")
    try:
        update_data = {
            "status": "confirmed",
            "notes": "Test admin update"
        }
        response = requests.put(
            f"{BASE_URL}/admin/bookings/{booking_id}",
            json=update_data
        )
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Error: {e}")

# 4. Test DELETE /api/admin/bookings/{id}
if booking_id:
    print(f"\n4. Testing DELETE /api/admin/bookings/{booking_id}")
    try:
        response = requests.delete(f"{BASE_URL}/admin/bookings/{booking_id}")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Error: {e}")

print("\n✅ Test complete!")