from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db, Shipment
from app.services.llm_service import get_chatbot_response

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    tracking_id: str | None = None

class ChatResponse(BaseModel):
    response: str
    shipment_data: dict | None = None

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    # Get shipment data if tracking_id provided
    shipment_data = None
    if request.tracking_id:
        shipment = db.query(Shipment).filter(
            Shipment.tracking_id == request.tracking_id
        ).first()
        if shipment:
            shipment_data = {
                "tracking_id": shipment.tracking_id,
                "status": shipment.status,
                "current_location": shipment.current_location,
                "eta": shipment.eta.isoformat() if shipment.eta else None,
                "delay_risk": shipment.delay_risk
            }
    
    # Get AI response
    response = await get_chatbot_response(request.message, shipment_data)
    
    return ChatResponse(
        response=response,
        shipment_data=shipment_data
    )