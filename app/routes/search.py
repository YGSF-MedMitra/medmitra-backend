from fastapi import APIRouter
from app.services.symptom_matcher import match_symptom
from app.services.medicine_search import search_medicine
from app.services.typo_handler import correct_typo
from app.services.emergency_detector import detect_emergency

router = APIRouter()

@router.get("/symptom-search")
def symptom_search(query: str):

    emergency = detect_emergency(query)

    result = match_symptom(query)

    return {
        "query": query,
        "matched_symptom": result,
        "emergency_check": emergency,
        "confidence": 0.91
    }

@router.get("/medicine-search")
def medicine_search(query: str):

    typo_result = correct_typo(query)

    result = search_medicine(query)

    return {
        "query": query,
        "medicine": result,
        "typo_suggestion": typo_result,
        "confidence": 0.89
    }