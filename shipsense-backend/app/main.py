from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.database import init_db
from app.routes import shipments, chatbot, predictions

settings = get_settings()

app = FastAPI(
    title="ShipSense API",
    description="AI-Powered Shipment Tracking & Delivery Prediction System",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update with your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
@app.on_event("startup")
async def startup_event():
    init_db()

# Routes
app.include_router(shipments.router, prefix="/api/shipments", tags=["Shipments"])
app.include_router(chatbot.router, prefix="/api/chatbot", tags=["Chatbot"])
app.include_router(predictions.router, prefix="/api/predictions", tags=["Predictions"])

@app.get("/")
async def root():
    return {
        "message": "ShipSense API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}