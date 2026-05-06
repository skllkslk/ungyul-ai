from fastapi import APIRouter, Depends
from app.core.security import verify_internal_api_key
from app.models.saju import SajuCalculateRequest, SajuCalculateResponse
from app.services.saju_service import generate_saju_profile

router = APIRouter(
    prefix="/ai/saju",
    tags=["saju"],
    dependencies=[Depends(verify_internal_api_key)],
)


@router.post("/calculate", response_model=SajuCalculateResponse)
def calculate(req: SajuCalculateRequest):
    return generate_saju_profile(req)
