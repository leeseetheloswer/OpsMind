# app/api/ops_routes.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/analyze")
def analyze_test():
    return {"msg": "Hello, this is OpsMind"}