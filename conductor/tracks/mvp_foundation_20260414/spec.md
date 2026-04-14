# Specification: MVP Foundation: Career OS Scaffolding and Dashboard

## 🎯 Goal
Establish the core hybrid architecture (FastAPI + React 19) and the initial user experience (Dashboard) for the AutoCareer.AI Next-Gen platform.

## 🏗️ Architecture
- **Backend:** FastAPI (Python 3.12+) serving as the agent orchestrator.
- **Frontend:** Next.js 15 (React 19) providing a high-performance, streaming-ready UI.
- **Communication:** Server-Sent Events (SSE) for real-time progress updates during job analysis.

## 🎨 UI/UX Design
- **Theme:** High-contrast dark mode.
- **Colors:** Primary Navy (#0A2540), Accent Neon Green (#00FF9D).
- **Components:** Sidebar navigation, Dashboard metrics, and a "New Vacancy" analysis input.

## 🔌 API Endpoints
- `GET /`: Health check.
- `POST /analyze`: Accepts a job URL and streams analysis progress and results via SSE.

## ✅ Acceptance Criteria
- [ ] Backend server runs and responds to health checks.
- [ ] Frontend displays the Dashboard with the correct branding.
- [ ] Analysis input triggers a simulated SSE stream from the backend.
- [ ] Streaming data is correctly displayed in the UI (progress bars/status).
