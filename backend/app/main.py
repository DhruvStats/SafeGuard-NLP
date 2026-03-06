from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.services.summarizer import MedicalSummarizer
from app.services.safety_gate import SafetyGate

app = FastAPI(title="SafeGuard-NLP API", version="1.0.0")
summarizer = MedicalSummarizer()
safety_gate = SafetyGate()

class DocumentRequest(BaseModel):
    text: str

@app.post("/api/summarize")
async def summarize_doc(request: DocumentRequest):
    # 1. Input Validation (Safety Gate)
    if not safety_gate.is_safe(request.text):
        raise HTTPException(status_code=400, detail="Potential PII or Unsafe Content detected.")
    
    # 2. Generate Summary
    summary = summarizer.generate(request.text)
    
    # 3. Output Validation (Check for Hallucinations)
    if not safety_gate.validate_output(request.text, summary):
        return {"summary": summary, "warning": "Low confidence score detected."}
        
    return {"summary": summary, "status": "verified"}

