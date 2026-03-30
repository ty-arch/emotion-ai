from fastapi import APIRouter
from app.services.emotion_service import detect_emotion
from pydantic import BaseModel

router = APIRouter()

class EmotionRequest(BaseModel):
    text: str

class EmotionResponse(BaseModel):
    text: str
    emotion: str
    confidence: float

@router.post("/detect-emotion", response_model=EmotionResponse)
def detect_emotion_endpoint(request: EmotionRequest):
    result = detect_emotion(request.text)
    return EmotionResponse(
        text=request.text,
        emotion=result["emotion"],
        confidence=result["confidence"]
    )
