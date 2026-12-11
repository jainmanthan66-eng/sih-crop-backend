
            status = "Warning"
            recommendation = "Overwatering detected for Wheat. Pause irrigation."
    else:
        if moisture < 30:from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SIH Crop Management API")

class CropDataInput(BaseModel):
    farmer_name: str
    crop_name: str
    soil_moisture_percentage: float

@app.post("/check-crop")
def analyze_crop_health(data: CropDataInput):
    crop = data.crop_name.strip().lower()
    moisture = data.soil_moisture_percentage
    status = "Healthy"
    recommendation = "Everything looks great! Maintain current care."
    
    if crop == "rice" or crop == "paddy":
        if moisture < 40:
            status = "Critical Warning"
            recommendation = "Rice requires high water standing. Start your irrigation pumps immediately!"
        elif moisture > 80:
            status = "Warning"
            recommendation = "Water level is excessively high. Ensure proper drainage to avoid root rot."
    elif crop == "wheat":
        if moisture < 20:
            status = "Critical Warning"
            recommendation = "Soil is too dry for Wheat. Schedule watering within the next 24 hours."
        elif moisture > 50:
            status = "Warning"
            recommendation = "Soil moisture is low. Consider watering your crops soon."

    return {
        "message": f"Hello {data.farmer_name}, here is your live agricultural status report.",
        "crop_evaluated": data.crop_name,
        "current_moisture": f"{moisture}%",
        "health_status": status,
        "action_required": recommendation
    }
