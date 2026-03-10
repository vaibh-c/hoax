# HOAX Platform — Backend (FastAPI)

The core execution engine of the HOAX Platform, responsible for orchestrating security agents and providing attack simulation data.

## 🧩 Architectural Design
- **Event-Driven Simulation**: Asynchronously generates 30 distinct execution events over a 5-minute window.
- **Agent Modules**:
    - `ReconAgent`: Port scanning and service discovery logic.
    - `VulnAgent`: CVE mapping and deep-packet analysis simulation.
    - `MockTelemetryAgent`: Synthetic NIDS/SIEM/WAF log injection.
    - `ReportingAgent`: Aggregates findings and remediation data.

## 🚀 Setup

### 1. Initialize Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Unix or MacOS:
source venv/bin/activate
```

### 2. Install Requirements
```bash
pip install -r requirements.txt
```

### 3. Start the Server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
API Documentation will be available at `http://localhost:8000/docs`.

## 📁 Directory Structure
- `agents/`: Independent agent logic.
- `main.py`: FastAPI application entry point.
- `config.py`: System-wide settings and constants.
