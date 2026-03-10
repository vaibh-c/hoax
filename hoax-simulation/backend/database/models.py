from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum as SQLEnum, JSON
from sqlalchemy.orm import relationship
import datetime
import enum
from .database import Base

class PhaseEnum(str, enum.Enum):
    target_init = "target_init"
    recon = "recon"
    vuln_scan = "vuln_scan"
    mock_telemetry = "mock_telemetry"
    reporting = "reporting"

class ExecutionStatusEnum(str, enum.Enum):
    pending = "pending"
    running = "running"
    completed = "completed"
    failed = "failed"

class Target(Base):
    __tablename__ = "targets"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    scope = Column(String)  # IP or domain
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    simulations = relationship("SimulationRun", back_populates="target")

class SimulationRun(Base):
    __tablename__ = "simulations"
    
    id = Column(Integer, primary_key=True, index=True)
    target_id = Column(Integer, ForeignKey("targets.id"))
    current_phase = Column(SQLEnum(PhaseEnum), default=PhaseEnum.target_init)
    status = Column(SQLEnum(ExecutionStatusEnum), default=ExecutionStatusEnum.pending)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    
    target = relationship("Target", back_populates="simulations")
    logs = relationship("ExecutionLog", back_populates="simulation")
    artifacts = relationship("EvidenceArtifact", back_populates="simulation")
    report = relationship("Report", back_populates="simulation", uselist=False)

class ExecutionLog(Base):
    __tablename__ = "execution_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    simulation_id = Column(Integer, ForeignKey("simulations.id"))
    phase = Column(SQLEnum(PhaseEnum))
    agent = Column(String)
    message = Column(Text)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    
    simulation = relationship("SimulationRun", back_populates="logs")

class EvidenceArtifact(Base):
    __tablename__ = "evidence_artifacts"
    
    id = Column(Integer, primary_key=True, index=True)
    simulation_id = Column(Integer, ForeignKey("simulations.id"))
    phase = Column(SQLEnum(PhaseEnum))
    artifact_type = Column(String) # e.g. "port_scan", "cve_list", "mock_telemetry_event"
    data = Column(JSON)
    validated = Column(Integer, default=1) # 1 for valid, 0 for failed validation
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    simulation = relationship("SimulationRun", back_populates="artifacts")

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    simulation_id = Column(Integer, ForeignKey("simulations.id"), unique=True)
    summary = Column(Text)
    vulnerabilities = Column(JSON)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    simulation = relationship("SimulationRun", back_populates="report")
