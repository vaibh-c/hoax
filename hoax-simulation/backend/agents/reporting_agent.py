import asyncio
from typing import Dict, Any, Tuple
from .base import BaseAgent
from sqlalchemy.orm import Session
from database.models import Report, EvidenceArtifact, PhaseEnum

class ReportingAgent(BaseAgent):
    name = "ReportingAgent"
    
    async def execute(self, sim_id: int, db: Session) -> Tuple[Dict[Any, Any], bool]:
        """
        Aggregate evidence and generate a final report.
        """
        await asyncio.sleep(1) # Simulate work
        
        # Gather evidence
        vuln_evidence = db.query(EvidenceArtifact).filter(
            EvidenceArtifact.simulation_id == sim_id,
            EvidenceArtifact.phase == PhaseEnum.vuln_scan
        ).first()
        
        telemetry_evidence = db.query(EvidenceArtifact).filter(
            EvidenceArtifact.simulation_id == sim_id,
            EvidenceArtifact.phase == PhaseEnum.mock_telemetry
        ).first()
        
        vulns = vuln_evidence.data.get("vulnerabilities", []) if vuln_evidence and vuln_evidence.data else []
        telemetry_count = telemetry_evidence.data.get("telemetry_generated", 0) if telemetry_evidence and telemetry_evidence.data else 0
        
        summary = f"Simulation Run {sim_id} completed. Found {len(vulns)} mock vulnerabilities and generated {telemetry_count} synthetic telemetry events."
        
        # Create report record
        report = Report(
            simulation_id=sim_id,
            summary=summary,
            vulnerabilities=vulns
        )
        db.add(report)
        db.commit()
        
        results = {
            "report_id": report.id,
            "status": "Generated"
        }
        
        return results, True
