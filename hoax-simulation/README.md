# HOAX Platform — Advanced BAS Architecture

![HOAX PLATFORM](/Users/vaibh/.gemini/antigravity/brain/59766fac-e430-4cb1-a58a-beeefd160e87/dashboard_recent_run_1773155214809.png)

## 🛡️ Project Overview

**HOAX Platform** is a professional-grade Breach and Attack Simulation (BAS) platform designed to automate and visualize the lifecycle of a security breach. It provides a unified environment for reconnaissance, vulnerability assessment, and telemetry simulation, offering security teams a realistic and engaging way to analyze their defensive posture.

### 🚩 Problem Statement
Traditional security testing—such as periodic penetration tests or automated scans—is often **static, siloed, and manual**. These methods fail to capture the prolonged, multi-stage nature of modern breaches. Organizations struggle to bridge the gap between initial reconnaissance and final reporting, often lacking the tools to simulate realistic network telemetry during an attack.

### 💡 The Solution
The HOAX Platform addresses these challenges through an **autonomous, agent-driven architecture**. By orchestrating specialized agents through a "Central Planner," the platform:
- **Simulates Full Lifecycles**: A continuous 5-minute execution window (300 seconds) that spans from initial sweep to final report generation.
- **Dynamic Target Assessment**: Supports mapping various targets (IPs, Hostnames) with run-specific log generation.
- **Live Intelligence Feed**: A high-fidelity, color-coded terminal monitor that tracks agent activity in real-time.
- **Automated Remediation**: Generates professional PDF reports with executive summaries, CVSS-ranked findings, and actionable solution strategies.

---

## 🚀 Key Features

- **Live Execution Monitor**: Watch agents perform port sweeps, service banner grabbing, and vulnerability matching.
- **Agent Orchestration**: Modular design featuring `ReconAgent`, `VulnAgent`, `MockTelemetryAgent`, and `ReportingAgent`.
- **Integrated CVE database**: Real-time cross-referencing against critical vulnerabilities (e.g., CVE-2021-23017, CVE-2023-38408).
- **Glassmorphism UI**: A premium, high-contrast dark mode interface built with Framer Motion for smooth transitions.
- **Actionable Reporting**: Instantly transition from raw execution data to a downloadable executive PDF report.

---

## 🛠️ Tech Stack

### Frontend
- **Framework**: [Next.js 15+](https://nextjs.org/) (App Router & Server Components)
- **Styling**: [Tailwind CSS v4](https://tailwindcss.com/)
- **Animations**: [Framer Motion](https://www.framer.com/motion/)
- **Icons**: [Lucide React](https://lucide.dev/)
- **Reporting**: [jsPDF](https://github.com/parallax/jsPDF) & [jspdf-autotable](https://github.com/simonbengtsson/jspdf-autotable)

### Backend
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python)
- **Validation**: [Pydantic v2](https://docs.pydantic.dev/)
- **Server**: [Uvicorn](https://www.uvicorn.org/)
- **Database**: [SQLAlchemy](https://www.sqlalchemy.org/)

---

## 🏁 Getting Started

### Prerequisites
- [Node.js 18+](https://nodejs.org/)
- [Python 3.10+](https://www.python.org/)

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn main:app --reload
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:3000` to launch the platform.

---

## 📁 Repository Structure
```text
hoax-simulation/
├── backend/            # FastAPI service & Agent logic
├── frontend/           # Next.js 15 UI
└── README.md           # Project Documentation
```

---

## ⚖️ License
This project is proprietary. All rights reserved.
