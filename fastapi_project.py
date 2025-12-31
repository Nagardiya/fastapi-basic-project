from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Hotel Management API")

# ---------- Room Class ----------
class Room:
    def __init__(self, number, rent):
        self.number = number
        self.rent = rent
        self.status = "Not Occupied"
        self.name = ""
        self.mobile = ""
        self.city = ""

    def occupy(self, name, mobile, city):
        if self.status == "Occupied":
            return False
        self.status = "Occupied"
        self.name = name
        self.mobile = mobile
        self.city = city
        return True


# ---------- Initialize Rooms ----------
rooms = {}
for i in range(1, 11):
    rent = 300 if i <= 3 else 650 if i <= 6 else 900
    rooms[i] = Room(i, rent)


# ---------- Request Models ----------
class OccupyRequest(BaseModel):
    name: str
    mobile: str
    city: str


class AbilityRequest(BaseModel):
    budget: int


# ---------- APIs ----------

@app.get("/")
def home():
    return {"message": "Hotel Management API Running"}


# A️⃣ Show all rooms
@app.get("/rooms")
def show_rooms():
    return [
        {
            "room_no": room.number,
            "status": room.status,
            "rent": room.rent
        }
        for room in rooms.values()
    ]


# B️⃣ Customer ability
@app.post("/rooms/{room_no}/ability")
def customer_ability(room_no: int, data: AbilityRequest):
    if room_no not in rooms:
        raise HTTPException(status_code=404, detail="Invalid Room Number")

    room = rooms[room_no]

    if room.status == "Occupied":
        return {"message": f"Room {room_no} is already occupied"}

    if data.budget >= room.rent:
        days = data.budget // room.rent
        remaining = data.budget % room.rent
        return {
            "room_no": room_no,
            "days": days,
            "remaining_balance": remaining
        }

    return {
        "message": "Not enough budget",
        "rent": room.rent,
        "your_budget": data.budget
    }


# C️⃣ Add / Occupy Room
@app.post("/rooms/{room_no}/occupy")
def occupy_room(room_no: int, data: OccupyRequest):
    if room_no not in rooms:
        raise HTTPException(status_code=404, detail="Invalid Room Number")

    room = rooms[room_no]
    success = room.occupy(data.name, data.mobile, data.city)

    if not success:
        raise HTTPException(status_code=400, detail="Room already occupied")

    return {"message": f"Room {room_no} successfully occupied"}


# D️⃣ Room Detail
@app.get("/rooms/{room_no}")
def room_detail(room_no: int):
    if room_no not in rooms:
        raise HTTPException(status_code=404, detail="Invalid Room Number")

    room = rooms[room_no]
    return {
        "room_no": room.number,
        "status": room.status,
        "rent": room.rent,
        "name": room.name,
        "mobile": room.mobile,
        "city": room.city
    }
