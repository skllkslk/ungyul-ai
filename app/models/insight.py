from datetime import date
from typing import List, Optional
from pydantic import BaseModel


class DailyReportItem(BaseModel):
    date: date
    mood: Optional[str] = None
    content: Optional[str] = None


class WeeklyInsightRequest(BaseModel):
    userId: int
    periodStartDate: date
    periodEndDate: date
    profileSummary: Optional[str] = None
    dailyReports: List[DailyReportItem] = []


class WeeklyInsightResponse(BaseModel):
    title: str
    summary: str
    interpretation: str
    actionSuggestions: List[str]
