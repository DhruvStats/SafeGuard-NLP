from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import motor.motor_asyncio
import datetime

app = FastAPI()

# Enable CORS for React Frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB Connection for Audit Logs
client = motor.motor_asyncio.AsyncIOMotorClient("mongodb://db:27017")
db = client.safeguard_db
collection = db.medical_records

class SymptomRequest(BaseModel):
    text: str

# Expanded logic with 25 symptoms for a "Strong" AI demonstration
DIAGNOSIS_MAP = {
    "fever": {"condition": "Viral Infection", "medicines": "Paracetamol", "dosage": "500mg", "timing": "Every 6h", "severity": "Low"},
    "cough": {"condition": "Bronchitis", "medicines": "Cough Syrup", "dosage": "10ml", "timing": "Morning/Night", "severity": "Low"},
    "chest pain": {"condition": "Cardiac Emergency", "medicines": "Aspirin", "dosage": "325mg", "timing": "Immediate", "severity": "High"},
    "headache": {"condition": "Tension Headache", "medicines": "Ibuprofen", "dosage": "400mg", "timing": "As needed", "severity": "Low"},
    "shortness of breath": {"condition": "Asthma/Pulmonary", "medicines": "Albuterol", "dosage": "2 puffs", "timing": "Every 4h", "severity": "High"},
    "sore throat": {"condition": "Pharyngitis", "medicines": "Lozenges", "dosage": "1 unit", "timing": "Every 3h", "severity": "Low"},
    "nausea": {"condition": "Gastritis", "medicines": "Antacid", "dosage": "20mg", "timing": "Before meals", "severity": "Low"},
    "dizziness": {"condition": "Vertigo/Anemia", "medicines": "Iron Supps", "dosage": "1 tab", "timing": "Daily", "severity": "Medium"},
    "fatigue": {"condition": "Chronic Fatigue", "medicines": "Vitamin B12", "dosage": "1 tab", "timing": "Morning", "severity": "Low"},
    "back pain": {"condition": "Muscle Strain", "medicines": "Muscle Relaxant", "dosage": "Variable", "timing": "Night", "severity": "Low"},
    "stomach ache": {"condition": "Indigestion", "medicines": "Bismuth", "dosage": "30ml", "timing": "Every 1h", "severity": "Low"},
    "skin rash": {"condition": "Dermatitis", "medicines": "Hydrocortisone", "dosage": "Thin layer", "timing": "Twice daily", "severity": "Low"},
    "joint pain": {"condition": "Arthritis", "medicines": "Naproxen", "dosage": "250mg", "timing": "Twice daily", "severity": "Medium"},
    "blurred vision": {"condition": "Ocular Strain/Migraine", "medicines": "Eye Drops", "dosage": "2 drops", "timing": "Every 4h", "severity": "High"},
    "ear ache": {"condition": "Otitis Media", "medicines": "Amoxicillin", "dosage": "500mg", "timing": "Every 8h", "severity": "Medium"},
    "runny nose": {"condition": "Allergic Rhinitis", "medicines": "Loratadine", "dosage": "10mg", "timing": "Daily", "severity": "Low"},
    "constipation": {"condition": "Fiber Deficiency", "medicines": "Laxative", "dosage": "1 dose", "timing": "Night", "severity": "Low"},
    "diarrhea": {"condition": "Food Poisoning", "medicines": "Loperamide", "dosage": "2mg", "timing": "After loose stool", "severity": "Low"},
    "insomnia": {"condition": "Sleep Disorder", "medicines": "Melatonin", "dosage": "3mg", "timing": "Before bed", "severity": "Low"},
    "anxiety": {"condition": "Generalized Anxiety", "medicines": "Therapy/SSRI", "dosage": "Consult MD", "timing": "Morning", "severity": "Medium"},
    "heartburn": {"condition": "Acid Reflux", "medicines": "Omeprazole", "dosage": "20mg", "timing": "Before breakfast", "severity": "Low"},
    "muscle cramps": {"condition": "Dehydration/Electrolytes", "medicines": "Magnesium", "dosage": "200mg", "timing": "Night", "severity": "Low"},
    "sneezing": {"condition": "Seasonal Allergy", "medicines": "Cetirizine", "dosage": "10mg", "timing": "Daily", "severity": "Low"},
    "numbness": {"condition": "Nerve Compression", "medicines": "Vitamin B Complex", "dosage": "1 tab", "timing": "Daily", "severity": "High"},
    "bloating": {"condition": "Irritable Bowel", "medicines": "Simethicone", "dosage": "80mg", "timing": "After meals", "severity": "Low"}
}

@app.post("/predict")
async def predict_condition(request: SymptomRequest):
    input_text = request.text.lower().strip()
    result = DIAGNOSIS_MAP.get(input_text, {
        "condition": "General Condition / Unknown",
        "medicines": "Consult a Professional",
        "dosage": "N/A", "timing": "N/A", "severity": "Low"
    })
    
    # Save to MongoDB
    await collection.insert_one({
        "input": input_text,
        "prediction": result["condition"],
        "severity": result["severity"],
        "timestamp": datetime.datetime.now()
    })
    return result

@app.get("/history")
async def get_history():
    cursor = collection.find().sort("timestamp", -1).limit(10)
    history = await cursor.to_list(length=10)
    for h in history: h["_id"] = str(h["_id"])
    return history

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)