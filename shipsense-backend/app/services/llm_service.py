from app.config import get_settings
import httpx

settings = get_settings()

async def get_chatbot_response(message: str, shipment_data: dict | None = None):
    """
    Get AI chatbot response using Google AI or OpenAI.
    """
    
    # Prepare context
    context = "You are a helpful shipping assistant for ShipSense."
    if shipment_data:
        context += f"\n\nShipment Details:\n"
        context += f"- Tracking ID: {shipment_data['tracking_id']}\n"
        context += f"- Status: {shipment_data['status']}\n"
        context += f"- Location: {shipment_data['current_location']}\n"
        context += f"- ETA: {shipment_data['eta']}\n"
        context += f"- Delay Risk: {shipment_data['delay_risk']}\n"
    
    # Use Google AI (Gemini)
    if settings.google_api_key:
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent?key={settings.google_api_key}",
                    json={
                        "contents": [{
                            "parts": [{
                                "text": f"{context}\n\nUser: {message}"
                            }]
                        }]
                    }
                )
                data = response.json()
                return data['candidates'][0]['content']['parts'][0]['text']
        except Exception as e:
            return f"I'm having trouble connecting right now. Error: {str(e)}"
    
    # Fallback: Simple response
    return f"Thank you for your message: '{message}'. Our AI service is currently being set up."