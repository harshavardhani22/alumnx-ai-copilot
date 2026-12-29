# Alumnx AI Copilot 🚀

**An AI-powered conversational career assistant for knowledge discovery, resume analysis, job recommendations, and conversation analytics.**

Alumnx AI Copilot is a WhatsApp-style web application designed to help users explore career-related information, understand their professional profiles, and discover relevant job opportunities through a conversational interface.

The project is being developed as part of the **Alumnx AI Labs FDE Talent Hunt**.

---

## ✨ Features

### 1. Conversational AI Interface
- WhatsApp-inspired chat experience.
- Interactive conversations with message history.
- Chat interface for career-related queries.
- User-friendly message input and response display.

### 2. Knowledge-Based Question Answering
- Designed to answer questions using the official Alumnx Knowledge Base.
- Retrieval-Augmented Generation (RAG) architecture.
- Context-aware responses using retrieved information.
- Intended fallback when sufficient supporting information is unavailable.
- Source references for improved answer transparency.

### 3. Resume Analysis and Job Recommendations
- Resume upload interface.
- Support planned for PDF and DOCX documents.
- Extraction of skills, experience, and qualifications.
- Integration planned with the Alumnx Jobs MCP server.
- Job recommendations based on resume relevance.
- Job links and relevance explanations.

### 4. Analytics Dashboard
- Conversation activity monitoring.
- Question-category analysis.
- User satisfaction tracking.
- Sentiment analysis.
- Token usage and estimated API cost tracking.

### 5. User Feedback
- Happy, Neutral, and Not Happy feedback options.
- Feedback collection for response-quality evaluation.
- Distinction between user-provided feedback and AI-evaluated sentiment.

---

## 🏗️ System Architecture

The application follows a modular, orchestrated agent architecture.

```text
                  USER
                    |
                    v
          React / Web Chat Interface
                    |
                    v
              FastAPI Backend
                    |
                    v
             Agent Orchestrator
                    |
          +---------+---------+
          |         |         |
          v         v         v
      Knowledge   Resume   Analytics
       Workflow  Workflow  Workflow
          |         |         |
          v         v         v
       RAG +      Resume    Feedback +
      pgvector    Parsing   Sentiment
          |         |
          v         v
       Gemini    Alumnx Jobs
        API        MCP
          |         |
          +----+----+
               |
               v
        PostgreSQL Database
               |
               v
        Response to User
```

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend prototype | HTML, CSS, JavaScript |
| Planned frontend | React, TypeScript, Vite |
| Planned backend | Python, FastAPI |
| Planned AI model | Google Gemini API |
| Planned orchestration | LangGraph |
| Planned RAG | Embeddings, pgvector |
| Planned database | PostgreSQL |
| Planned resume parsing | PyMuPDF, python-docx |
| Planned job integration | Alumnx Jobs MCP |
| Planned analytics | Recharts |
| Planned testing | Pytest, HTTPX |
| Planned deployment | Docker, Render, Vercel |

---

## 🚀 Getting Started

### Prerequisites
- A modern web browser such as Google Chrome.
- Git (optional, for cloning the repository).

### Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/alumnx-ai-copilot.git
```

**2. Navigate to the project folder**

```bash
cd alumnx-ai-copilot
```

**3. Open the HTML application**

Open `alumnx_ai_copilot.html` in your browser.

Alternatively, use the VS Code Live Server extension.

---

## 🔐 Security Considerations

The planned backend integration will follow these security practices:

- Store API keys and MCP credentials in environment variables.
- Never commit `.env` files or private credentials.
- Validate uploaded resume file types and sizes.
- Handle API failures and timeouts safely.
- Restrict access to stored conversation and resume information.

---

## 📊 Current Project Status

| Module | Status |
|---|---|
| Web chat interface | Frontend prototype |
| Knowledge-based Q&A | Backend integration pending |
| Resume analysis | Backend integration pending |
| Alumnx Jobs MCP | Integration pending |
| Job recommendation ranking | Integration pending |
| Analytics dashboard | Frontend prototype |
| Feedback interface | Frontend prototype |
| Persistent conversation memory | Backend integration pending |
| Token and cost tracking | Backend integration pending |

**Note:** The current repository contains a frontend prototype. Features described as planned or pending should not be considered fully implemented until their backend integrations are completed and tested.

---

## 🔮 Future Improvements

- Integrate Gemini for AI-powered responses.
- Implement RAG using the official Alumnx Knowledge Base.
- Connect the Alumnx Jobs MCP server.
- Add resume parsing and personalized job ranking.
- Implement persistent chat history using PostgreSQL.
- Add token-level usage and cost tracking.
- Deploy the complete application with a secure backend.

---

## 👩‍💻 Developer

**Harshavardhani Balusu**

- GitHub: https://github.com/harshavardhani22

---

## 📄 Project Information

Developed for the **Alumnx AI Labs FDE Talent Hunt – 2026–2027**.

