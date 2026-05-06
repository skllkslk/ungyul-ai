from fastapi import APIRouter, Depends
from app.core.security import verify_internal_api_key
from app.models.insight import WeeklyInsightRequest, WeeklyInsightResponse
from app.services.insight_service import generate_weekly_insight

router = APIRouter(
    prefix="/ai/insights",
    tags=["insights"],
    dependencies=[Depends(verify_internal_api_key)],
)


@router.post("/weekly/generate", response_model=WeeklyInsightResponse)
def generate_weekly(req: WeeklyInsightRequest):
    return generate_weekly_insight(req)
