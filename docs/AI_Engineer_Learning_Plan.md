# AI Engineer Roadmap & Capstone Project Plan

**Start Date:** 01/09/2026 (Tue, 1 Sept 2026)
**Duration:** 20 weeks (~5 months)
**Goal:** Become job-ready as an AI Engineer by learning core skills *and* simultaneously building a real, working AI-powered web application — backend, AI/RAG pipeline, and a proper React frontend.

**Tech Stack**
- **Backend/Web:** Python (FastAPI)
- **Frontend:** React (Vite) — with vanilla HTML/JS as an early throwaway prototype
- **AI/ML:** Python (scikit-learn, PyTorch, Hugging Face, OpenAI/Anthropic SDK, LangChain)
- **Database:** SQLite (dev) → MSSQL (production-style, using SQLAlchemy + pyodbc)
- **Other tools:** Git/GitHub, Docker (basic), Postman, Figma or just pen-and-paper (wireframing), VS Code

---

## The Capstone Project: "AI Knowledge Assistant"

A web app where a user can:
1. Register/login (auth)
2. Upload documents (PDF/text)
3. Chat with an AI that answers questions using those documents (RAG — Retrieval Augmented Generation)
4. See chat history saved per user in a database
5. Get AI-powered extras: summarization, sentiment analysis, or a recommendation feature

This single project evolves week by week — you are not building throwaway exercises, you are building production skills into one portfolio-ready app.

---

## UX Wireframe (low-fidelity)

Four core screens, kept deliberately simple so the UI never becomes the bottleneck for learning the AI/backend parts:

1. **Login / Register** — email + password fields, single primary "Log in" button, link to switch to register.
2. **Dashboard (document library)** — left sidebar nav (Documents / Chat / Account), an "Upload" button top-right, and a list of uploaded documents each with a delete icon.
3. **Chat screen** — a message thread (user messages right-aligned, AI answers left-aligned), each AI answer tagged with the source document it pulled from, and an input bar with a send button at the bottom.
4. **Upload modal** — a dashed drag-and-drop drop-zone for PDFs, with Cancel/Upload actions.

Design principles to carry through implementation:
- Keep the sidebar nav consistent across Dashboard and Chat — it's the app's spine.
- Always show which document an AI answer came from (builds trust in RAG output).
- Keep the upload flow to a single modal, not a separate page — reduces friction.
- Wireframe first in low-fidelity (boxes and labels only, no colors/fonts) before touching React — this is intentionally what you build in Week 14 before writing components.

### 5. System Architecture (high-level)
```
[React Frontend (Vite)]
        |
        v
[FastAPI Backend] --- [Auth Service (JWT)]
        |
        +--> [Document Service] --> [Vector Store (FAISS/Chroma)]
        |
        +--> [Chat/RAG Service] --> [LLM API (OpenAI/Anthropic/local model)]
        |
        v
[Database Layer (SQLAlchemy)] --> [SQLite (dev) / MSSQL (prod)]
```

---

## Requirements Document

### 1. Functional Requirements
| ID | Requirement |
|----|-------------|
| FR1 | User can register and log in securely (JWT-based auth) |
| FR2 | User can upload a document (PDF/TXT) |
| FR3 | System extracts text and stores embeddings for retrieval |
| FR4 | User can chat with an AI that answers based on uploaded docs (RAG) |
| FR5 | Chat history is persisted per user in the database |
| FR6 | User can view/delete their uploaded documents |
| FR7 | System exposes REST APIs for all above actions |
| FR8 | React frontend consumes all APIs with a clean, responsive UI |
| FR9 | Basic admin dashboard to view usage stats (optional stretch) |

### 2. Non-Functional Requirements
| ID | Requirement |
|----|-------------|
| NFR1 | API response time < 3s for chat (excluding LLM latency) |
| NFR2 | Passwords hashed (bcrypt), no plaintext storage |
| NFR3 | Code organized in modular, testable structure (routers/services/models on backend; components/hooks/services on frontend) |
| NFR4 | App runs locally via Docker Compose (frontend + backend + db) |
| NFR5 | Basic unit tests for core backend services and key React components |
| NFR6 | Environment secrets (API keys, DB creds) via `.env`, never hardcoded |

### 3. Milestones
| Milestone | Target Week | Deliverable |
|-----------|-------------|-------------|
| M1 | Week 4 | Working FastAPI CRUD app with SQLite, basic auth |
| M2 | Week 8 | MSSQL migration + document upload & storage working |
| M3 | Week 12 | RAG chat pipeline functional (retrieval + LLM answer) |
| M4 | Week 17 | React frontend fully wired to backend, wireframe implemented end-to-end |
| M5 | Week 20 | Full app polished, Dockerized, deployed, documented on GitHub |

---

## Weekly Plan

### Phase 1: Python & Web Foundations (Weeks 1–4)

**Week 1 (01/09 – 07/09): Python Refresher & Environment Setup**
- Learn: OOP in Python, virtual envs, pip, type hints, error handling
- Setup: Install Python 3.12, VS Code, Git, create GitHub repo `ai-knowledge-assistant`
- Implement: Simple CLI To-Do app using classes + file storage (warm-up exercise)
- Deliverable: GitHub repo initialized with README and project structure

**Week 2 (08/09 – 14/09): Web Basics with FastAPI**
- Learn: HTTP basics, REST principles, FastAPI routing, Pydantic models
- Implement: Basic FastAPI app with `/health`, `/items` CRUD endpoints (in-memory)
- Deliverable: FastAPI app running locally with Swagger docs (`/docs`) working

**Week 3 (15/09 – 21/09): Databases — SQLite + SQLAlchemy**
- Learn: SQL basics, ORM concepts, SQLAlchemy models, Alembic migrations
- Implement: Replace in-memory storage with SQLite via SQLAlchemy; create `User` and `Document` models
- Deliverable: Persistent CRUD API backed by SQLite

**Week 4 (22/09 – 28/09): Authentication & M1 Milestone**
- Learn: Password hashing (bcrypt), JWT tokens, OAuth2 password flow in FastAPI
- Implement: `/register` and `/login` endpoints; protect routes with JWT
- Deliverable: **M1 — Working FastAPI CRUD app with SQLite, basic auth**

---

### Phase 2: Backend Depth & Database Scaling (Weeks 5–8)

**Week 5 (29/09 – 05/10): File Uploads & Storage**
- Learn: Handling file uploads in FastAPI, text extraction (PyPDF2/pdfplumber)
- Implement: `/documents/upload` endpoint that saves file + extracts raw text
- Deliverable: Users can upload PDFs; text is extracted and stored

**Week 6 (06/10 – 12/10): MSSQL Migration**
- Learn: Installing MSSQL (or Azure SQL free tier), pyodbc/SQLAlchemy MSSQL dialect
- Implement: Migrate models from SQLite to MSSQL; update connection config to support both via env variable
- Deliverable: App runs against MSSQL locally

**Week 7 (13/10 – 19/10): API Design Best Practices**
- Learn: Pagination, filtering, error handling standards, API versioning, testing with Postman
- Implement: Add pagination to `/documents`, proper error responses, request validation
- Deliverable: Clean, documented API collection (Postman/Swagger)

**Week 8 (20/10 – 26/10): Testing & M2 Milestone**
- Learn: Pytest basics, mocking DB/services, test coverage
- Implement: Unit tests for auth and document services
- Deliverable: **M2 — MSSQL migration + document upload/storage working, with tests**

---

### Phase 3: AI/ML Foundations & LLM Integration (Weeks 9–12)

**Week 9 (27/10 – 02/11): AI/ML Fundamentals**
- Learn: Core ML concepts (supervised/unsupervised), NumPy/Pandas, scikit-learn basics
- Implement: Small standalone exercise — text classification (spam/ham) with scikit-learn
- Deliverable: Jupyter notebook with a working classifier + evaluation metrics

**Week 10 (03/11 – 09/11): NLP & Embeddings**
- Learn: Tokenization, embeddings, vector similarity, intro to transformers (Hugging Face)
- Implement: Generate embeddings for uploaded document text using a sentence-transformer model
- Deliverable: Script that converts document chunks into embeddings

**Week 11 (10/11 – 16/11): Vector Store & Retrieval**
- Learn: Vector databases (FAISS or ChromaDB), chunking strategies, similarity search
- Implement: Store embeddings in FAISS/Chroma; build a `/search` endpoint returning relevant chunks for a query
- Deliverable: Working semantic search over uploaded documents

**Week 12 (17/11 – 23/11): LLM Integration & M3 Milestone**
- Learn: Prompt engineering, LLM APIs (OpenAI/Anthropic), LangChain basics for RAG chains
- Implement: `/chat` endpoint — retrieve relevant chunks + send to LLM + return grounded answer
- Deliverable: **M3 — RAG chat pipeline functional (retrieval + LLM answer)**

---

### Phase 4: Backend Polish — Chat Memory (Week 13)

**Week 13 (24/11 – 30/11): Chat History & Context Management**
- Learn: Conversation memory patterns, context window management, storing structured chat logs
- Implement: Persist chat history per user/session in DB; support multi-turn conversations
- Deliverable: Chat history visible and retrievable per user via API

---

### Phase 5: React Frontend (Weeks 14–17)

**Week 14 (01/12 – 07/12): React Fundamentals & Wireframe Implementation**
- Learn: JSX, components, props vs state, `useState`/`useEffect`, project setup with Vite
- Implement: Scaffold the React app; build the 4 wireframed screens as static components (Login, Dashboard, Chat, Upload modal) with no live data yet — pure UI shell
- Deliverable: Navigable React app matching the wireframe, running on `localhost:5173`

**Week 15 (08/12 – 14/12): Routing, Auth & API Integration**
- Learn: React Router, calling REST APIs (fetch/axios), storing JWT (memory/context, not localStorage for sensitive data), protected routes
- Implement: Wire Login/Register screens to the FastAPI `/register` and `/login` endpoints; redirect to Dashboard on success; protect Dashboard/Chat routes
- Deliverable: Real login flow working end-to-end against your backend

**Week 16 (15/12 – 21/12): State Management, Upload & Chat UI**
- Learn: Lifting state up / Context API (or a lightweight store like Zustand), controlled forms, handling file uploads from the browser, rendering a scrolling message list
- Implement: Wire the Upload modal to `/documents/upload`; wire document list to `/documents`; wire Chat screen to `/chat` with the source-document tag shown per answer
- Deliverable: Fully interactive Dashboard + Chat screens backed by real data

**Week 17 (22/12 – 28/12): Polish, Loading/Error States & M4 Milestone**
- Learn: Loading skeletons, error boundaries, optimistic UI vs. spinners, basic accessibility (labels, focus states)
- Implement: Add loading states for chat responses and uploads, error messages for failed requests, empty states (no documents yet)
- Deliverable: **M4 — React frontend fully wired to backend, wireframe implemented end-to-end**

---

### Phase 6: Dockerization, Testing & Deployment (Weeks 18–20)

**Week 18 (29/12 – 04/01): Dockerization & Extra AI Feature**
- Learn: Docker basics, multi-stage builds, Docker Compose for multi-service apps (React + API + DB)
- Implement: Dockerize frontend and backend; add one extra AI feature (summarization endpoint or sentiment analysis) surfaced in the React UI
- Deliverable: `docker-compose up` runs the full stack (frontend, backend, db) locally

**Week 19 (05/01 – 11/01): Testing Pass & Documentation**
- Learn: React Testing Library basics, writing a README others can follow, architecture diagrams
- Implement: Add a few component tests (Login form, Chat input); finalize backend test coverage; write full README with setup instructions and architecture diagram
- Deliverable: Tested app with clear documentation

**Week 20 (12/01 – 18/01): Deployment & M5 Milestone**
- Learn: Deploying a React app (Vercel/Netlify) and a FastAPI app (Render/Railway), environment variable management in deployment, CORS configuration
- Implement: Deploy both frontend and backend; connect to a hosted MSSQL/Azure SQL instance; do a final end-to-end smoke test
- Deliverable: **M5 — Full app polished, Dockerized, deployed, documented on GitHub as a portfolio piece**

---

## Suggested Daily Rhythm (per week)
- **2 weekdays:** Learn theory/concepts (courses, docs, videos) — ~1–1.5 hrs
- **3 weekdays:** Hands-on implementation on the project — ~1.5–2 hrs
- **Weekend (1 session):** Review, debug, write notes, commit to GitHub, plan next week

## Tracking Your Progress
- Commit code to GitHub at least every 2–3 days
- Keep a `LEARNING_LOG.md` in your repo — one line per day on what you learned/built
- At the end of each phase, write a short retrospective: what worked, what to revisit

## Stretch Goals (after Week 20, optional)
- Add streaming responses (SSE or WebSockets) for chat, with a typing-indicator in React
- Add a local open-source LLM option (Ollama) alongside API-based LLMs
- Add role-based access control (admin vs regular user), reflected as a conditional nav item in React
- Add a proper high-fidelity design pass in Figma once the low-fidelity wireframe has proven the flow
- Add an evaluation harness for RAG answer quality

---

*Save this file locally and check off tasks weekly. Adjust dates if a week needs to shift — the phase order and milestones matter more than the exact calendar dates.*
