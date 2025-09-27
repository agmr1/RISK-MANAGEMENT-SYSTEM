from sqlmodel import Session, select
from . import models

# Users
def create_user(session: Session, user: models.User):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def list_users(session: Session):
    return session.exec(select(models.User)).all()

# Risks
def create_risk(session: Session, risk: models.Risk):
    risk.score = risk.probability * risk.impact
    session.add(risk)
    session.commit()
    session.refresh(risk)
    return risk

def list_risks(session: Session):
    return session.exec(select(models.Risk)).all()

def get_risk(session: Session, risk_id: int):
    return session.get(models.Risk, risk_id)

def update_risk(session: Session, risk_id: int, **kwargs):
    risk = session.get(models.Risk, risk_id)
    if risk:
        for k, v in kwargs.items():
            setattr(risk, k, v)
        risk.score = risk.probability * risk.impact
        session.add(risk)
        session.commit()
        session.refresh(risk)
    return risk

def delete_risk(session: Session, risk_id: int):
    risk = session.get(models.Risk, risk_id)
    if risk:
        session.delete(risk)
        session.commit()
    return risk

# Mitigation
def create_mitigation(session: Session, mitigation: models.Mitigation):
    session.add(mitigation)
    session.commit()
    session.refresh(mitigation)
    return mitigation

def list_mitigations(session: Session, risk_id: int):
    return session.exec(select(models.Mitigation).where(models.Mitigation.risk_id==risk_id)).all()

def update_mitigation_status(session: Session, mitigation_id: int, status: str):
    mitigation = session.get(models.Mitigation, mitigation_id)
    if mitigation:
        mitigation.status = status
        session.add(mitigation)
        session.commit()
        session.refresh(mitigation)
    return mitigation
