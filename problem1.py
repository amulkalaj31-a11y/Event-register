from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
import qrcode
import uuid

app = FastAPI()

# Simulated Database
registrations = []
EVENT_CAPACITY = 100

class Participant(BaseModel):
    name: str
    email: EmailStr
    category: str  # e.g., Student, Professional, VIP

@app.post("/register")
async def register_user(participant: Participant):
    # 1. Smart Capacity Check
    if len(registrations) >= EVENT_CAPACITY:
        raise HTTPException(status_code=400, detail="Event is at full capacity.")

    # 2. Duplicate Check
    if any(p['email'] == participant.email for p in registrations):
        raise HTTPException(status_code=400, detail="Email already registered.")

    # 3. Generate Unique ID and Smart QR Data
    registration_id = str(uuid.uuid4())[:8]
    
    user_data = {
        "reg_id": registration_id,
        "name": participant.name,
        "email": participant.email,
        "category": participant.category
    }
    
    registrations.append(user_data)

    # 4. Generate QR Code (The "Smart" Ticket)
    qr = qrcode.make(f"TicketID: {registration_id} | Name: {participant.name}")
    qr.save(f"tickets/{registration_id}.png")

    return {
        "status": "Success", 
        "message": f"Welcome {participant.name}!",
        "registration_id": registration_id
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)