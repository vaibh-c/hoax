import asyncio
from typing import Dict, Any
from sqlalchemy.orm import Session
from database.models import SimulationRun, ExecutionLog, ExecutionStatusEnum, PhaseEnum, EvidenceArtifact
import datetime

# Import agent stubs (to be implemented)
from agents.recon_agent import ReconAgent
from agents.vuln_agent import VulnAgent
from agents.mock_telemetry_agent import MockTelemetryAgent
from agents.reporting_agent import ReportingAgent

class CentralPlanner:
    """
    Central Orchestrator. Agents DO NOT communicate with each other.
    All state transitions and evidence validations flow through here.
    """
    
    def __init__(self, db: Session, simulation_id: int):
        self.db = db
        self.sim_id = simulation_id
        
        # Initialize agents
        self.recon = ReconAgent()
        self.vuln = VulnAgent()
        self.telemetry = MockTelemetryAgent()
        self.reporter = ReportingAgent()
        
    def _log(self, phase: PhaseEnum, agent: str, message: str):
        log = ExecutionLog(
            simulation_id=self.sim_id,
            phase=phase,
            agent=agent,
            message=message
        )
        self.db.add(log)
        self.db.commit()

    def _save_evidence(self, phase: PhaseEnum, artifact_type: str, data: Dict[Any, Any], valid: bool):
        artifact = EvidenceArtifact(
            simulation_id=self.sim_id,
            phase=phase,
            artifact_type=artifact_type,
            data=data,
            validated=1 if valid else 0
        )
        self.db.add(artifact)
        self.db.commit()

    def _update_status(self, phase: PhaseEnum, status: ExecutionStatusEnum):
        sim = self.db.query(SimulationRun).filter(SimulationRun.id == self.sim_id).first()
        if sim:
            sim.current_phase = phase
            sim.status = status
            if status in [ExecutionStatusEnum.completed, ExecutionStatusEnum.failed]:
                sim.completed_at = datetime.datetime.utcnow()
            self.db.commit()

    async def run_planner(self):
        """Simulate the phases sequentially, stopping if evidence validation fails."""
        
        sim = self.db.query(SimulationRun).filter(SimulationRun.id == self.sim_id).first()
        if not sim:
            return
            
        target_scope = sim.target.scope
        
        try:
            self._update_status(PhaseEnum.target_init, ExecutionStatusEnum.running)
            self._log(PhaseEnum.target_init, "Central Planner", f"Initialized target scope: {target_scope}")
            
            # 1. Recon
            self._update_status(PhaseEnum.recon, ExecutionStatusEnum.running)
            recon_results, recon_valid = await self.recon.execute(target_scope)
            self._save_evidence(PhaseEnum.recon, "recon_data", recon_results, recon_valid)
            self._log(PhaseEnum.recon, "ReconAgent", f"Recon completed. Valid: {recon_valid}")
            
            if not recon_valid:
                self._update_status(PhaseEnum.recon, ExecutionStatusEnum.failed)
                return
                
            # 2. Vulnerability Scan
            self._update_status(PhaseEnum.vuln_scan, ExecutionStatusEnum.running)
            vuln_results, vuln_valid = await self.vuln.execute(recon_results)
            self._save_evidence(PhaseEnum.vuln_scan, "cve_data", vuln_results, vuln_valid)
            self._log(PhaseEnum.vuln_scan, "VulnAgent", f"Vulnerability scan completed. Valid: {vuln_valid}")
            
            if not vuln_valid:
                self._update_status(PhaseEnum.vuln_scan, ExecutionStatusEnum.failed)
                return
                
            # 3. Mock Telemetry Generation (replaces Exploitation)
            self._update_status(PhaseEnum.mock_telemetry, ExecutionStatusEnum.running)
            telemetry_results, tele_valid = await self.telemetry.execute(vuln_results, target_scope)
            self._save_evidence(PhaseEnum.mock_telemetry, "telemetry_logs", telemetry_results, tele_valid)
            self._log(PhaseEnum.mock_telemetry, "MockTelemetryAgent", f"Telemetry generated. Valid: {tele_valid}")
            
            if not tele_valid:
                self._update_status(PhaseEnum.mock_telemetry, ExecutionStatusEnum.failed)
                return
                
            # 4. Reporting
            self._update_status(PhaseEnum.reporting, ExecutionStatusEnum.running)
            report_data, rep_valid = await self.reporter.execute(self.sim_id, self.db)
            self._log(PhaseEnum.reporting, "ReportingAgent", "Report generated successfully")
            
            self._update_status(PhaseEnum.reporting, ExecutionStatusEnum.completed)
            
        except Exception as e:
            self._log(PhaseEnum.target_init, "Central Planner", f"Fatal error: {str(e)}")
            self._update_status(PhaseEnum.reporting, ExecutionStatusEnum.failed)
