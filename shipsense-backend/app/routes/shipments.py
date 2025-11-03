from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
from app.database import get_db, Shipment, ShipmentStatus, DelayRisk

router = APIRouter()

class ShipmentCreate(BaseModel):
    tracking_id: str
    status: ShipmentStatus
    origin: str
    destination: str
    current_location: str
    eta: datetime
    delay_risk: DelayRisk = DelayRisk.LOW

class ShipmentResponse(BaseModel):
    id: int
    tracking_id: str
    status: ShipmentStatus
    origin: str
    destination: str
    current_location: str
    eta: datetime
    delay_risk: DelayRisk
    delay_risk_percentage: float
    
    class Config:
        from_attributes = True

@router.post("/", response_model=ShipmentResponse)
async def create_shipment(shipment: ShipmentCreate, db: Session = Depends(get_db)):
    db_shipment = Shipment(**shipment.dict())
    db.add(db_shipment)
    db.commit()
    db.refresh(db_shipment)
    return db_shipment

@router.get("/", response_model=List[ShipmentResponse])
async def get_shipments(db: Session = Depends(get_db)):
    return db.query(Shipment).all()

@router.get("/{tracking_id}", response_model=ShipmentResponse)
async def get_shipment(tracking_id: str, db: Session = Depends(get_db)):
    shipment = db.query(Shipment).filter(Shipment.tracking_id == tracking_id).first()
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipment