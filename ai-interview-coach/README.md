# AI Interview Coach

AI Interview Coach is a full-stack project that lets users practice mock interviews, receive scored feedback, and get improvement suggestions.

## Features
- Start a mock interview with role-specific questions
- Record and upload answers (text or audio)
- AI scores answers on clarity, relevance, and confidence
- Actionable feedback + suggested rewrites
- Admin panel with question sets and metrics
- CI workflow, Dockerfile, and deployment-ready config

## Tech stack
- Frontend: React + Vite + Tailwind
- Backend: FastAPI (Python)
- Vector DB: FAISS (local) / optional Pinecone
- LLMs: OpenAI-compatible or any provider (pluggable)

## Quickstart (local)
1. Backend: 
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn app:app --reload --port 8000
   ```
2. Frontend:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
3. Open http://localhost:3000

## Files of interest
- backend/app.py : FastAPI server and endpoints
- backend/interview.py : core interview logic + AI integration (placeholder)
- frontend/src : React app with practice UI and admin pages
- docs/ : API docs, demo script, slides

## Notes
Replace `OPENAI_API_KEY` and vector DB credentials in `.env` before running features that call external APIs.
