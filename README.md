# 🏛️ LexRAG: Agentic AI for Legal & Finance

![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)
![Next.js](https://img.shields.io/badge/Next.js-14-black.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-00a393.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**LexRAG** is an enterprise-grade, Agentic AI platform designed for the intelligent analysis of complex legal and financial documents. Moving beyond basic RAG, this platform utilizes a Supervisor Agent architecture, Hybrid Retrieval (Graph + Vector + Sparse), and Continuous Evaluation pipelines.

---

## ✨ Enterprise Features

- **🧠 Agentic Routing (LangGraph)**: Queries are analyzed by a Supervisor Agent and routed to specialized sub-graphs (e.g., Factual Extraction, Legal Reasoning).
- **🕸️ Hybrid Retrieval**: Combines semantic meaning (**Qdrant**), exact keyword matching (**Elasticsearch**), and entity relationship extraction (**Neo4j**).
- **🛡️ Built-in Verifier**: Answers are cross-checked against source chunks by an internal verification agent to strictly prevent hallucination.
- **📊 Continuous Evaluation**: Automated CI pipelines test the LLM's outputs for *Faithfulness* and *Answer Relevance* against a golden dataset.
- **👁️ Telemetry First**: Deep integration with LangSmith traces every agent thought process, tool execution, and LLM call.

---

## 🏗️ System Architecture

```mermaid
graph TD
    User((User)) -->|Query| UI(Next.js Frontend)
    UI -->|API Request| API(FastAPI Backend)
    
    subgraph Agentic Orchestration [LangGraph Orchestrator]
        API --> Supervisor[Supervisor Agent]
        Supervisor -->|Routing| Factual[Factual Graph]
        Supervisor -->|Routing| Reasoning[Reasoning Graph]
    end
    
    subgraph Hybrid Retrieval Engine
        Factual --> Qdrant[(Qdrant Vector DB)]
        Reasoning --> Neo4j[(Neo4j Knowledge Graph)]
        Reasoning --> Elastic[(Elasticsearch)]
    end
    
    Qdrant --> ReRanker[Cross-Encoder Re-Ranker]
    Neo4j --> ReRanker
    Elastic --> ReRanker
    
    ReRanker --> Generator[Generation Sub-Graph]
    Generator --> Verifier[Verification Agent]
    Verifier -->|Approved| API
```

*For a deep dive into the architecture and agent states, see our [Architecture Documentation](docs/ARCHITECTURE.md).*

---

## 🚀 Quick Start (Monorepo)

We use a root-level `Makefile` to orchestrate the entire platform.

### Prerequisites
- Node.js 18+
- Python 3.11+

### 1. Setup Environment
**Backend (Python):**
```bash
cd backend
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
cp .env.example .env
```
*⚠️ Important: Open `backend/.env` and add your `GEMINI_API_KEY` and `LANGCHAIN_API_KEY`.*

**Frontend (Next.js):**
*⚠️ Important for Windows Users: Your project folder name (`RAG-Legal & Finance`) contains an ampersand (`&`). This breaks Next.js scripts on Windows. Please rename the folder to `RAG-Legal-Finance` before running the frontend.*
```bash
cd frontend
npm install
```

### 2. Run the Platform
Since this project uses cloud instances for the databases (Qdrant, Neo4j, Elasticsearch, Redis) as configured in `.env`, no local Docker infrastructure is required.

Open two terminals to run the frontend and backend simultaneously:

**Terminal 1 (Backend API):**
```bash
cd backend
.venv\Scripts\python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 (Web UI):**
```bash
cd frontend
npm run dev
```

**Terminal 2 (Web UI):**
```bash
make dev-frontend
```

Navigate to `http://localhost:3000` to interact with the Agent!

---

## 🧪 Testing & Evaluation

This repository treats prompt engineering as software engineering. No prompt changes are merged without passing the evaluation suite.

- **Run Unit Tests**: `make test`
- **Run AI Evaluations**: `make eval`

*Learn more about our Faithfulness and Relevance metrics in our [Evaluation Documentation](docs/EVALUATION.md).*

---

## 🤝 Contributing
Please see our [Contributing Guidelines](CONTRIBUTING.md) for branch naming conventions and prompt management rules.

## 📄 License
This project is licensed under the MIT License.
