import asyncio
from typing import Dict, Any, Tuple
from .base import BaseAgent

class MockTelemetryAgent(BaseAgent):
    name = "MockTelemetryAgent"
    
    async def execute(self, vuln_data: Dict[Any, Any], target_scope: str) -> Tuple[Dict[Any, Any], bool]:
        """
        Generate synthetic log events to test defensive telemetry setups
        without actually executing an exploit payload.
        """
        await asyncio.sleep(3) # Simulate work
        
        events = []
        for vuln in vuln_data.get("vulnerabilities", []):
            if "nginx" in vuln["description"].lower() or "cve-2021-23017" in vuln["cve"].lower():
                events.append({
                    "type": "NIDS_ALERT",
                    "signature": "ET EXPLOIT Possible Nginx Resolver 1-Byte Overwrite",
                    "src_ip": "10.0.0.100", # Simulated attacker
                    "dst_ip": target_scope,
                    "dst_port": 80
                })
            elif "ssh" in vuln["description"].lower() or "cve-2023-38408" in vuln["cve"].lower():
                events.append({
                    "type": "HIDS_ALERT",
                    "signature": "Suspicious ssh-agent forwarding behavior detected",
                    "host": target_scope,
                    "process": "sshd"
                })
                
        results = {
            "telemetry_generated": len(events),
            "events": events
        }
        
        # Validation: Did we successfully map the vulns to mock events?
        is_valid = len(events) >= 0 # Always valid for this mock
        return results, is_valid
