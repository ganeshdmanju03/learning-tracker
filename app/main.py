from datetime import date
from typing import List
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Learning Tracker")

class StudyLogIn(BaseModel):
    topic: str = Field(min_length=2, max_length=80)
    minutes: int = Field(ge=1, le=600)
    notes: str | None = Field(default=None, max_length=500)

class StudyLogOut(StudyLogIn):
    id: int
    day: str  # YYYY-MM-DD

_logs: List[StudyLogOut] = []
_next_id = 1

@app.post("/logs", status_code=201, response_model=StudyLogOut)
def create_log(payload: StudyLogIn):
    global _next_id
    entry = StudyLogOut(
        id=_next_id,
        day=str(date.today()),
        **payload.model_dump(),
    )
    _logs.append(entry)
    _next_id += 1
    return entry

@app.get("/logs/today", response_model=list[StudyLogOut])
def get_today_logs():
    today = str(date.today())
    return [x for x in _logs if x.day == today]
