from sqlalchemy import create_engine, Column, String, Integer, Float, DateTime, Enum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from app.config import get_settings
import enum

settings = get_settings()

# Database engine
engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Enums
class ShipmentStatus(str, enum.Enum):
    IN_PORT = "In Port"
    ON_SEA = "On Sea"
    CUSTOMS = "Customs"
    DELIVERED = "Delivered"

class DelayRisk(str, enum.Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

# Models
class Shipment(Base):
    __tablename__ = "shipments"
    
    id = Column(Integer, primary_key=True, index=True)
    tracking_id = Column(String, unique=True, index=True, nullable=False)
    status = Column(Enum(ShipmentStatus), nullable=False)
    origin = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    current_location = Column(String)
    eta = Column(DateTime)
    delay_risk = Column(Enum(DelayRisk), default=DelayRisk.LOW)
    delay_risk_percentage = Column(Float, default=0.0)
    port_congestion = Column(Float, default=0.0)
    weather_severity = Column(Float, default=0.0)
    carrier_reliability = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create tables
def init_db():
    Base.metadata.create_all(bind=engine)