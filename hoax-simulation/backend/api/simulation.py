from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from database.database import get_db
from database.models import Target, SimulationRun, ExecutionLog, PhaseEnum, ExecutionStatusEnum, Report
from pydantic import BaseModel
from typing import List
from planner.engine import CentralPlanner
import asyncio

router = APIRouter()

class TargetCreate(BaseModel):
    name: str
    scope: str

@router.post("/targets", response_model=dict)
def create_target(req: TargetCreate, db: Session = Depends(get_db)):
    target = Target(name=req.name, scope=req.scope)
    db.add(target)
    db.commit()
    db.refresh(target)
    return {"id": target.id, "name": target.name, "scope": target.scope}

@router.get("/targets", response_model=List[dict])
def list_targets(db: Session = Depends(get_db)):
    targets = db.query(Target).all()
    return [{"id": t.id, "name": t.name, "scope": t.scope} for t in targets]

@router.post("/{target_id}/start")
def start_simulation(target_id: int, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    target = db.query(Target).filter(Target.id == target_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")
        
    sim = SimulationRun(target_id=target.id, current_phase=PhaseEnum.target_init, status=ExecutionStatusEnum.pending)
    db.add(sim)
    db.commit()
    db.refresh(sim)
    
    planner = CentralPlanner(db, sim.id)
    background_tasks.add_task(planner.run_planner)
    
    return {"message": "Simulation started", "simulation_id": sim.id}

@router.get("/{sim_id}/status")
def get_simulation_status(sim_id: int, db: Session = Depends(get_db)):
    sim = db.query(SimulationRun).filter(SimulationRun.id == sim_id).first()
    if not sim:
        raise HTTPException(status_code=404, detail="Simulation not found")
        
    logs = db.query(ExecutionLog).filter(ExecutionLog.simulation_id == sim.id).order_by(ExecutionLog.timestamp.asc()).all()
    formatted_logs = [{"phase": l.phase, "agent": l.agent, "message": l.message, "timestamp": l.timestamp} for l in logs]
    
    return {
        "simulation_id": sim.id,
        "status": sim.status,
        "current_phase": sim.current_phase,
        "logs": formatted_logs
    }

@router.get("/{sim_id}/report")
def get_simulation_report(sim_id: int, db: Session = Depends(get_db)):
    report = db.query(Report).filter(Report.simulation_id == sim_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not ready or simulation not found")
        
    return {
        "simulation_id": sim_id,
        "summary": report.summary,
        "vulnerabilities": report.vulnerabilities
    }
