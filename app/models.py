from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    role: str = "staff"   # admin, manager, staff

class Risk(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    category: str         # Finansial, Operasional, Proyek
    probability: int      # 1-5
    impact: int           # 1-5
    score: int            # probability * impact
    description: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Mitigation(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    risk_id: int = Field(foreign_key="risk.id")
    action_plan: str
    status: str = "Planned"  # Planned, In Progress, Done
