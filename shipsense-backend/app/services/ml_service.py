import numpy as np
from app.database import DelayRisk

def predict_delay(port_congestion: float, weather_severity: float, carrier_reliability: float):
    """
    Simple ML prediction model for demonstration.
    In production, this would load a trained model.
    """
    # Weighted calculation
    delay_score = (
        port_congestion * 0.4 +
        weather_severity * 0.35 +
        (1 - carrier_reliability) * 0.25
    )
    
    # Convert to percentage
    delay_percentage = min(delay_score * 100, 100)
    
    # Determine risk level
    if delay_percentage < 30:
        risk_level = DelayRisk.LOW
    elif delay_percentage < 60:
        risk_level = DelayRisk.MEDIUM
    else:
        risk_level = DelayRisk.HIGH
    
    return {
        "delay_percentage": round(delay_percentage, 2),
        "risk_level": risk_level
    }

# For production: Load trained model
# import joblib
# model = joblib.load('models/delay_model.pkl')
# prediction = model.predict([[port_congestion, weather_severity, carrier_reliability]])