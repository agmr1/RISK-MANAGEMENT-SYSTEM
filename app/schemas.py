from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: str
    role: Optional[str] = "staff"

class RiskCreate(BaseModel):
    title: str
    category: str
    probability: int
    impact: int
    description: Optional[str] = None

class MitigationCreate(BaseModel):
    risk_id: int
    action_plan: str
    status: Optional[str] = "Planned"
