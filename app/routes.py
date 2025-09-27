from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from .database import get_session
from . import crud, models, schemas

router = APIRouter()

# Users
@router.post("/users")
def add_user(payload: schemas.UserCreate, session: Session = Depends(get_session)):
    user = models.User.from_orm(payload)
    return crud.create_user(session, user)

@router.get("/users")
def get_users(session: Session = Depends(get_session)):
    return crud.list_users(session)

# Risks
@router.post("/risks")
def add_risk(payload: schemas.RiskCreate, session: Session = Depends(get_session)):
    risk = models.Risk.from_orm(payload)
    return crud.create_risk(session, risk)

@router.get("/risks")
def get_risks(session: Session = Depends(get_session)):
    return crud.list_risks(session)

@router.get("/risks/{risk_id}")
def get_risk(risk_id: int, session: Session = Depends(get_session)):
    risk = crud.get_risk(session, risk_id)
    if not risk:
        raise HTTPException(status_code=404, detail="Risk not found")
    return risk

@router.patch("/risks/{risk_id}")
def update_risk(risk_id: int, payload: schemas.RiskCreate, session: Session = Depends(get_session)):
    updated = crud.update_risk(session, risk_id, **payload.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Risk not found")
    return updated

@router.delete("/risks/{risk_id}")
def delete_risk(risk_id: int, session: Session = Depends(get_session)):
    deleted = crud.delete_risk(session, risk_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Risk not found")
    return {"detail": "Risk deleted"}

# Mitigation
@router.post("/mitigations")
def add_mitigation(payload: schemas.MitigationCreate, session: Session = Depends(get_session)):
    mitigation = models.Mitigation.from_orm(payload)
    return crud.create_mitigation(session, mitigation)

@router.get("/risks/{risk_id}/mitigations")
def get_mitigations(risk_id: int, session: Session = Depends(get_session)):
    return crud.list_mitigations(session, risk_id)

@router.patch("/mitigations/{mitigation_id}")
def update_mitigation_status(mitigation_id: int, status: str, session: Session = Depends(get_session)):
    updated = crud.update_mitigation_status(session, mitigation_id, status)
    if not updated:
        raise HTTPException(status_code=404, detail="Mitigation not found")
    return updated
