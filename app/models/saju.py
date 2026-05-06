from datetime import date, time
from typing import Optional
from pydantic import BaseModel


class SajuCalculateRequest(BaseModel):
    userId: int
    birthDate: date
    birthTime: Optional[time] = None
    isLunar: bool = False
    gender: Optional[str] = None


class Pillar(BaseModel):
    cheongan: str
    jiji: str


class SajuCalculateResponse(BaseModel):
    userId: int
    solarDate: str
    yearPillar: Pillar
    monthPillar: Pillar
    dayPillar: Pillar
    hourPillar: Pillar
    dayMaster: str
    dayMasterDescription: str
    profileText: str
    sajuRawJson: str
