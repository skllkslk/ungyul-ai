from fastapi import APIRouter

router = APIRouter(prefix="/ai/insights", tags=["insights"])

@router.post("/weekly/generate")
def generate_weekly_insight():
    return {
        "title": "이번 주 운결 흐름",
        "summary": "이번 주는 회복과 정리가 중요한 흐름입니다.",
        "interpretation": "기록을 보면 피로와 집중 저하가 반복되고 있습니다.",
        "actionSuggestions": [
            "목표를 줄이기",
            "수면 패턴 점검하기",
            "하루 1개 완료하기"
        ]
    }