from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from app.database import get_db, Shipment, DelayRisk
from app.services.ml_service import predict_delay

router = APIRouter()

class PredictionRequest(BaseModel):
    tracking_id: str
    port_congestion: float
    weather_severity: float
    carrier_reliability: float

class PredictionResponse(BaseModel):
    tracking_id: str
    delay_risk: DelayRisk
    delay_risk_percentage: float
    predicted_eta: datetime

@router.post("/", response_model=PredictionResponse)
async def predict(request: PredictionRequest, db: Session = Depends(get_db)):
    # Get shipment
    shipment = db.query(Shipment).filter(
        Shipment.tracking_id == request.tracking_id
    ).first()
    
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    
    # Predict delay
    prediction = predict_delay(
        request.port_congestion,
        request.weather_severity,
        request.carrier_reliability
    )
    
    # Update shipment
    shipment.delay_risk_percentage = prediction["delay_percentage"]
    shipment.delay_risk = prediction["risk_level"]
    shipment.port_congestion = request.port_congestion
    shipment.weather_severity = request.weather_severity
    shipment.carrier_reliability = request.carrier_reliability
    
    db.commit()
    db.refresh(shipment)
    
    return PredictionResponse(
        tracking_id=shipment.tracking_id,
        delay_risk=shipment.delay_risk,
        delay_risk_percentage=shipment.delay_risk_percentage,
        predicted_eta=shipment.eta
    )