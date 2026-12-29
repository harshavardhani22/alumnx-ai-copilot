# Alumnx AI Copilot – Architecture

## Customer problem
Alumnx needs a conversational web experience that helps prospective learners understand its programs and cohorts, and helps candidates discover relevant jobs from their resumes. The platform also needs operational visibility into questions, satisfaction, sentiment and model usage.

## Components
1. React + TypeScript client: chat, session history, resume upload, job search, feedback and analytics.
2. FastAPI application: validation, API endpoints, file parsing and orchestration.
3. Knowledge retrieval: chunked approved Knowledge Base content, ranked retrieval and grounded response generation.
4. Gemini: answer synthesis and token metadata when configured.
5. Resume workflow: PDF/DOCX extraction, skill/experience profile and Alumnx Jobs MCP search.
6. PostgreSQL/SQLite: conversations, messages, feedback, sentiment, resume metadata and token usage.

## Chat sequence
User message → FastAPI → load conversation context → classify intent → retrieve relevant KB passages → Gemini grounded generation → citations/abstention → persist message and token usage → return response.

## Resume sequence
Resume upload → validate file type/size → extract text → identify skills and qualifications → invoke Alumnx MCP search_jobs_by_resume → normalize/rank returned jobs → display title, source link and match explanation. Never invoke post_job.

## Analytics sequence
Every request stores message/token usage and an AI-evaluated sentiment record. Explicit user ratings are stored separately with source `human_provided`. Dashboard aggregates both sources separately.

## Security
Secrets remain in backend environment variables. The MCP URL is personal and never sent to the browser. Uploads are limited to PDF/DOCX and 8 MB. Resume data is not persisted as raw file content. Production deployment should add authentication, authorization, rate limiting, encrypted storage and retention/deletion controls.

## Scale-up path
Replace in-memory lexical retrieval with persistent embeddings in pgvector; use async DB sessions and background ingestion; add authenticated user ownership to every record; normalize MCP tool output to a typed Job schema; instrument traces and add evaluation datasets.
