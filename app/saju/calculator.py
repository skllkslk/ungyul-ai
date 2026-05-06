"""
사주팔자(四柱八字) 계산 모듈
년주·월주·일주·시주를 천간지지(天干地支)로 반환한다.
음력 변환은 korean_lunar_calendar 라이브러리를 사용한다.
"""
from datetime import date, time
from typing import Optional
from korean_lunar_calendar import KoreanLunarCalendar

CHEONGAN = ["갑", "을", "병", "정", "무", "기", "경", "신", "임", "계"]
JIJI = ["자", "축", "인", "묘", "진", "사", "오", "미", "신", "유", "술", "해"]

# 시주 기준 시간 (시작 시각, 지지 인덱스)
HOUR_JIJI = [
    (23, 0), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5),
    (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11),
]

# 월지: 1월=인(2), 절기 무시하고 월 기준 근사치
MONTH_JIJI_OFFSET = 2  # 1월 → 인(인덱스 2)

DAY_MASTER_MAP = {
    "갑": "갑목(甲木) — 곧게 자라는 큰 나무, 추진력과 리더십",
    "을": "을목(乙木) — 유연하게 굽는 풀, 적응력과 친화력",
    "병": "병화(丙火) — 태양처럼 밝은 불, 열정과 표현력",
    "정": "정화(丁火) — 촛불처럼 은은한 불, 섬세함과 직관",
    "무": "무토(戊土) — 큰 산과 같은 흙, 안정감과 포용력",
    "기": "기토(己土) — 논밭과 같은 흙, 실용성과 세심함",
    "경": "경금(庚金) — 단단한 쇠, 결단력과 원칙",
    "신": "신금(辛金) — 정제된 금속, 예민함과 완벽주의",
    "임": "임수(壬水) — 큰 강과 바다, 지혜와 포용",
    "계": "계수(癸水) — 이슬·비와 같은 물, 감수성과 내면의 깊이",
}


def _lunar_to_solar(birth_date: date, is_lunar: bool) -> date:
    if not is_lunar:
        return birth_date
    cal = KoreanLunarCalendar()
    cal.setLunarDate(birth_date.year, birth_date.month, birth_date.day, False)
    solar = cal.getSolarCalendar()
    return date(solar["year"], solar["month"], solar["day"])


def _year_pillar(year: int) -> tuple[str, str]:
    cheongan_idx = (year - 4) % 10
    jiji_idx = (year - 4) % 12
    return CHEONGAN[cheongan_idx], JIJI[jiji_idx]


def _month_pillar(year: int, month: int) -> tuple[str, str]:
    # 월지: 1월=인(2)부터 순서대로
    jiji_idx = (month - 1 + MONTH_JIJI_OFFSET) % 12
    # 월간: 연간 기준으로 결정 (년간 * 2 + 월 오프셋)
    year_cheongan_idx = (year - 4) % 10
    cheongan_idx = (year_cheongan_idx * 2 + month - 1) % 10
    return CHEONGAN[cheongan_idx], JIJI[jiji_idx]


def _day_pillar(solar_date: date) -> tuple[str, str]:
    # 기준일: 1900-01-31 = 갑자(甲子) 일주
    base = date(1900, 1, 31)
    diff = (solar_date - base).days
    cheongan_idx = diff % 10
    jiji_idx = diff % 12
    return CHEONGAN[cheongan_idx], JIJI[jiji_idx]


def _hour_pillar(birth_time: Optional[time], day_cheongan: str) -> tuple[str, str]:
    if birth_time is None:
        return "미상", "미상"
    hour = birth_time.hour
    # 23시 이후는 자시(0번)
    jiji_idx = 0
    for start_hour, idx in reversed(HOUR_JIJI):
        if hour >= start_hour or (start_hour == 23 and hour < 1):
            jiji_idx = idx
            break
    # 시간 천간: 일간 기준
    day_cheongan_idx = CHEONGAN.index(day_cheongan) if day_cheongan in CHEONGAN else 0
    cheongan_idx = (day_cheongan_idx * 2 + jiji_idx) % 10
    return CHEONGAN[cheongan_idx], JIJI[jiji_idx]


def calculate_saju(birth_date: date, birth_time: Optional[time], is_lunar: bool) -> dict:
    solar_date = _lunar_to_solar(birth_date, is_lunar)

    year_cheongan, year_jiji = _year_pillar(solar_date.year)
    month_cheongan, month_jiji = _month_pillar(solar_date.year, solar_date.month)
    day_cheongan, day_jiji = _day_pillar(solar_date)
    hour_cheongan, hour_jiji = _hour_pillar(birth_time, day_cheongan)

    return {
        "solarDate": solar_date.isoformat(),
        "yearPillar": {"cheongan": year_cheongan, "jiji": year_jiji},
        "monthPillar": {"cheongan": month_cheongan, "jiji": month_jiji},
        "dayPillar": {"cheongan": day_cheongan, "jiji": day_jiji},
        "hourPillar": {"cheongan": hour_cheongan, "jiji": hour_jiji},
        "dayMaster": day_cheongan,
        "dayMasterDescription": DAY_MASTER_MAP.get(day_cheongan, ""),
    }
