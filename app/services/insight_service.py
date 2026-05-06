import json
from openai import OpenAI
from app.core.config import settings
from app.models.insight import WeeklyInsightRequest, WeeklyInsightResponse

client = OpenAI(api_key=settings.openai_api_key)


def _build_prompt(req: WeeklyInsightRequest) -> str:
    reports_text = "\n".join([
        f"- {r.date} | 기분: {r.mood or '미입력'} | 내용: {r.content or '없음'}"
        for r in req.dailyReports
    ]) or "이번 주 기록 없음"

    return f"""당신은 사주명리학과 심리 상담을 결합한 '운결' 서비스의 AI 해석 엔진입니다.
사용자의 사주 프로필과 이번 주 일일 기록을 바탕으로 주간 해석 리포트를 작성해주세요.

[사주 프로필]
{req.profileSummary or "프로필 정보 없음"}

[이번 주 기록] ({req.periodStartDate} ~ {req.periodEndDate})
{reports_text}

[작성 지침]
- 사주의 일간(日干) 특성과 이번 주 기록의 흐름을 연결해서 해석하세요.
- 추상적인 사주 용어보다 실제 삶에 도움이 되는 언어로 풀어주세요.
- 비판하거나 부정적인 예언을 하지 말고, 성장과 흐름의 관점으로 서술하세요.
- 한국어로 작성하세요.

다음 JSON 형식으로만 응답하세요 (다른 텍스트 없이):
{{
  "title": "이번 주 운결 흐름 제목 (20자 이내)",
  "summary": "이번 주 전체 흐름 요약 (2~3문장)",
  "interpretation": "사주 프로필과 연결한 심층 해석 (3~5문장)",
  "actionSuggestions": ["제안1", "제안2", "제안3"]
}}"""


def generate_weekly_insight(req: WeeklyInsightRequest) -> WeeklyInsightResponse:
    response = client.chat.completions.create(
        model=settings.openai_model,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": "당신은 사주명리학 기반 AI 해석 엔진입니다. JSON 형식으로만 응답합니다.",
            },
            {"role": "user", "content": _build_prompt(req)},
        ],
    )

    data = json.loads(response.choices[0].message.content)
    return WeeklyInsightResponse(
        title=data["title"],
        summary=data["summary"],
        interpretation=data["interpretation"],
        actionSuggestions=data["actionSuggestions"],
    )
