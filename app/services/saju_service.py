import json
from app.models.saju import SajuCalculateRequest, SajuCalculateResponse
from app.saju.calculator import calculate_saju


def generate_saju_profile(req: SajuCalculateRequest) -> SajuCalculateResponse:
    saju = calculate_saju(req.birthDate, req.birthTime, req.isLunar)

    year_p = saju["yearPillar"]
    month_p = saju["monthPillar"]
    day_p = saju["dayPillar"]
    hour_p = saju["hourPillar"]

    profile_text = (
        f"일간: {saju['dayMaster']}({saju['dayMasterDescription']})\n"
        f"년주: {year_p['cheongan']}{year_p['jiji']} | "
        f"월주: {month_p['cheongan']}{month_p['jiji']} | "
        f"일주: {day_p['cheongan']}{day_p['jiji']} | "
        f"시주: {hour_p['cheongan']}{hour_p['jiji']}"
    )

    return SajuCalculateResponse(
        userId=req.userId,
        solarDate=saju["solarDate"],
        yearPillar=saju["yearPillar"],
        monthPillar=saju["monthPillar"],
        dayPillar=saju["dayPillar"],
        hourPillar=saju["hourPillar"],
        dayMaster=saju["dayMaster"],
        dayMasterDescription=saju["dayMasterDescription"],
        profileText=profile_text,
        sajuRawJson=json.dumps(saju, ensure_ascii=False),
    )
