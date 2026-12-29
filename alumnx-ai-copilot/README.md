# Alumnx AI Copilot

A full-stack AI career and program discovery assistant built for the Alumnx AI FDE Talent Hunt. Includes a WhatsApp-inspired chat UI, conversation persistence, knowledge-base retrieval, resume parsing, Alumnx MCP integration, feedback, sentiment and usage analytics.

## Features
- FastAPI backend and React + TypeScript frontend.
- Persistent conversations and messages (SQLite by default; PostgreSQL supported through `DATABASE_URL`).
- Knowledge-grounded chat with source snippets and an insufficient-evidence response.
- Gemini generation when `GEMINI_API_KEY` is configured; deterministic local fallback otherwise.
- PDF/DOCX resume text extraction and skill identification.
- Alumnx MCP integration using the official MCP Python client; personal URL remains server-side.
- Human feedback and AI-evaluated sentiment records.
- Token/cost fields and analytics endpoint.
- Responsive dashboard UI, settings and knowledge ingestion page.

## Requirements
Python 3.10+ and Node.js 18+.

## Run locally
### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env  # Windows; use cp on macOS/Linux
uvicorn app.main:app --reload --port 8000
```
Open http://localhost:8000/docs.

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. Optional `VITE_API_URL` can point the frontend at a deployed API.

## Configure integrations
Edit `backend/.env` (never commit it):
- `GEMINI_API_KEY`: Gemini API key for generated answers.
- `ALUMNX_MCP_URL`: your personal URL copied from Alumnx Jobs → Connect through MCP. Do not share it.
- `DATABASE_URL`: defaults to local SQLite; use a PostgreSQL URL for deployment.
- `MODEL_INPUT_COST_PER_MILLION` and `MODEL_OUTPUT_COST_PER_MILLION`: set according to the selected model's current pricing.

The MCP integration calls only `search_jobs_by_keyword` or `search_jobs_by_resume`; it does not call `post_job`. MCP tool schemas can vary, so if the portal expects different argument names, inspect the tool schema and update `services/mcp_jobs.py` accordingly.

## Load official Alumnx Knowledge Base
The bundled `backend/data/knowledge_base.txt` is deliberately a setup notice, not fabricated company information. Obtain the official document from the organizers, extract its text, and paste it into the Knowledge Base page, or call `POST /api/knowledge/ingest` with `{ "title": "Official Alumnx Knowledge Base", "text": "..." }`. The current lexical retrieval is a local baseline; for production-grade semantic retrieval, add embeddings and pgvector indexing.

## API routes
- `GET /api/health`
- `GET /api/conversations`
- `GET /api/conversations/{id}`
- `POST /api/chat`
- `POST /api/resume/analyse`
- `POST /api/jobs/search`
- `POST /api/feedback`
- `GET /api/analytics`
- `POST /api/knowledge/ingest`

## Important implementation notes / known limitations
- This is a runnable hackathon foundation, not a claim of production certification. Add authentication, rate limiting, malware scanning, retention controls and per-user authorization before exposing it publicly.
- Knowledge chunks are persisted in the database and currently use lexical matching. For semantic retrieval, add embedding generation and pgvector similarity indexing.
- The MCP response is returned as raw text pending confirmation of the exact tool result schema. Normalize the actual portal response into job cards after testing with your personal MCP URL.
- Token usage is populated when Gemini returns usage metadata; without a configured model, local fallback usage is zero. Cost estimates are zero until you set current pricing in `.env`.
- AI sentiment is a lightweight lexical baseline and should be upgraded to model-based classification with confidence and evaluation before claiming high accuracy.
- Resume files are processed in memory and not retained; test only with your own or synthetic resume as required by the challenge.

## Tests
```bash
cd backend
pytest
```
