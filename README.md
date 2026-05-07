# ComplianceOS 🏛️

**A multi-agent legal compliance RAG system powered by advanced LLMs and knowledge retrieval**

ComplianceOS is an enterprise-grade compliance analysis platform that combines Retrieval-Augmented Generation (RAG), multi-agent orchestration, and intelligent document processing to provide comprehensive legal compliance insights, risk assessments, and regulatory guidance.

---

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Development](#development)
- [Environment Variables](#environment-variables)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

- **Multi-Agent System**: Specialized agents for compliance analysis, retrieval, risk assessment, and report generation
- **RAG Architecture**: Hybrid retrieval combining semantic search (Qdrant vectors) and BM25 ranking
- **Document Management**: PDF ingestion with intelligent chunking and embedding
- **Multi-LLM Support**: Integration with Groq, OpenRouter, and OpenAI
- **FastAPI Backend**: High-performance REST API with automatic documentation
- **Streamlit Dashboard**: Interactive UI for compliance queries and document upload
- **LangGraph Workflows**: Orchestrated agent workflows with state management
- **Persistent Vector Store**: Qdrant-based document storage for efficient retrieval

---

## 🏗️ Architecture

```
ComplianceOS Architecture:

┌─────────────────────────────────────────────────────────────┐
│                   User Interface Layer                       │
│  ┌──────────────────────┐  ┌──────────────────────────────┐ │
│  │   Streamlit App      │  │   FastAPI REST API           │ │
│  │  (Interactive UI)    │  │  (Programmatic Access)       │ │
│  └──────────┬───────────┘  └──────────┬───────────────────┘ │
└─────────────┼──────────────────────────┼────────────────────┘
              │                          │
┌─────────────▼──────────────────────────▼────────────────────┐
│                    Agent Orchestration Layer                │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           LangGraph Compliance Workflow              │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────┐  │  │
│  │  │Compliance│ │Retrieval │ │  Risk    │ │ Report │  │  │
│  │  │ Agent    │ │ Agent    │ │ Agent    │ │ Agent  │  │  │
│  │  └──────────┘ └──────────┘ └──────────┘ └────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────┬──────────────────────────────────────────────┘
              │
┌─────────────▼──────────────────────────────────────────────┐
│               RAG & Data Retrieval Layer                    │
│  ┌──────────────────┐         ┌───────────────────────┐   │
│  │  Vector Store    │         │   Chunking &          │   │
│  │  (Qdrant)        │◄───────►│   Embeddings          │   │
│  │                  │         │                       │   │
│  │ • Semantic       │         │ • Sentence-           │   │
│  │   Search         │         │   Transformers        │   │
│  │ • BM25 Ranking   │         │ • PDF Processing      │   │
│  │ • Persistence    │         │ • Document Ingestion  │   │
│  └──────────────────┘         └───────────────────────┘   │
└─────────────┬──────────────────────────────────────────────┘
              │
┌─────────────▼──────────────────────────────────────────────┐
│              LLM Integration Layer                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Groq API │ OpenRouter API │ OpenAI API             │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 📦 Requirements

- **Python**: 3.11 or higher
- **Qdrant**: Vector database (local or cloud)
- **LLM API Keys**: At least one of (Groq, OpenRouter, OpenAI)
- **Hugging Face Token**: For embedding models
- **RAM**: 8GB+ recommended
- **Disk Space**: 2GB+ for vector store and documents

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-org/compliance-os.git
cd compliance-os
```

### 2. Create Virtual Environment

**Using venv:**
```bash
python -m venv venv
source venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # macOS/Linux
```

**Using uv (recommended):**
```bash
uv venv
source .venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

**Using pip:**
```bash
pip install -e .
```

**Using uv:**
```bash
uv sync
```

---

## ⚙️ Configuration

### 1. Environment Variables

Create a `.env` file in the project root:

```env
# LLM Providers
GROQ_API_KEY=your_groq_api_key
OPENROUTER_API_KEY=your_openrouter_api_key
OPENAI_API_KEY=your_openai_api_key

# Model Selection
LLM_PROVIDER=groq  # groq, openrouter, or openai
GROQ_MODEL=mixtral-8x7b-32768
OPENROUTER_MODEL=meta-llama/llama-2-70b-chat
OPENAI_MODEL=gpt-4-turbo

# Embeddings
HF_TOKEN=your_huggingface_token
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Vector Store (Qdrant)
QDRANT_URL=http://localhost:6333  # Local or cloud instance
QDRANT_COLLECTION=compliance_documents

# Optional
LOG_LEVEL=INFO
DEBUG=false
```

### 2. Qdrant Setup

**Option A: Docker (Local)**
```bash
docker run -d \
  --name qdrant \
  -p 6333:6333 \
  -v $(pwd)/qdrant_data:/qdrant/storage \
  qdrant/qdrant:latest
```

**Option B: Cloud**
Sign up at [qdrant.io](https://qdrant.io) and update `QDRANT_URL` in `.env`

---

## 🏃 Running the Application

### Option 1: FastAPI Backend (REST API)

Start the uvicorn server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Parameters:**
- `--reload`: Auto-reload on file changes (development only)
- `--host 0.0.0.0`: Listen on all network interfaces
- `--port 8000`: Server port

**Access API Documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Option 2: Streamlit Dashboard (Interactive UI)

```bash
streamlit run streamlit_app.py
```

The dashboard will open at `http://localhost:8501`

### Option 3: Production Deployment

**Using gunicorn with uvicorn workers:**
```bash
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --access-logfile - \
  --error-logfile -
```

---

## 📡 API Documentation

### Root Endpoint

```
GET /
```

Returns API status and metadata.

**Response:**
```json
{
  "message": "ComplianceOS API running"
}
```

### Upload Document

```
POST /upload
```

Upload and index a PDF document for compliance analysis.

**Parameters:**
- `file` (multipart/form-data): PDF file to upload

**Response:**
```json
{
  "message": "{filename} uploaded and indexed successfully."
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -H "accept: application/json" \
  -F "file=@document.pdf"
```

### Query Compliance

**Note:** Additional endpoints available - see interactive docs at `/docs` for complete API reference.

---

## 📁 Project Structure

```
compliance-os/
├── main.py                 # Entry point
├── streamlit_app.py        # Streamlit dashboard
├── pyproject.toml          # Project dependencies
├── README.md              # This file
│
├── app/
│   ├── main.py            # FastAPI application factory
│   │
│   ├── agents/            # Specialized AI agents
│   │   ├── compliance_agent.py     # Compliance analysis
│   │   ├── retrieval_agent.py      # Document retrieval
│   │   ├── risk_agent.py           # Risk assessment
│   │   └── report_agent.py         # Report generation
│   │
│   ├── api/
│   │   └── routes.py      # REST API endpoints
│   │
│   ├── core/
│   │   ├── config.py      # Configuration management
│   │   └── prompts.py     # Agent prompts
│   │
│   ├── rag/               # RAG implementation
│   │   ├── chunking.py    # Document chunking strategies
│   │   ├── embeddings.py  # Embedding generation
│   │   ├── index_document.py # Document indexing
│   │   ├── ingest.py      # Data ingestion pipeline
│   │   ├── retriever.py   # Retrieval logic
│   │   └── vector_store.py # Vector store interface
│   │
│   └── workflow/
│       └── compliance_workflow.py # LangGraph orchestration
│
├── data/
│   ├── raw/               # Original uploaded documents
│   └── processed/         # Processed data
│
├── notebooks/             # Jupyter notebooks (analysis)
│
├── tests/                 # Unit and integration tests
│
└── qdrant_data/           # Vector store data
    └── collection/
        └── compliance_documents/
```

---

## 🛠️ Development

### Code Style & Linting

```bash
# Format code
black app/

# Linting
ruff check app/

# Type checking
mypy app/
```

### Running Tests

```bash
pytest tests/ -v
pytest tests/ -v --cov=app
```

### Adding New Agents

1. Create agent class in `app/agents/new_agent.py`
2. Inherit from base agent pattern
3. Implement `analyze()` or `process()` method
4. Integrate into workflow in `app/workflow/compliance_workflow.py`

### Modifying Prompts

Edit system prompts in `app/core/prompts.py` for different agent behaviors.

---

## 🔐 Environment Variables Reference

| Variable | Type | Required | Description |
|----------|------|----------|-------------|
| `GROQ_API_KEY` | string | Yes* | API key for Groq LLM |
| `OPENROUTER_API_KEY` | string | Yes* | API key for OpenRouter |
| `HF_TOKEN` | string | Yes | Hugging Face token for embeddings |
| `LLM_PROVIDER` | string | Yes | LLM provider (groq, openrouter, openai) |
| `GROQ_MODEL` | string | No | Groq model identifier |
| `OPENROUTER_MODEL` | string | No | OpenRouter model identifier |
| `QDRANT_URL` | string | Yes | Qdrant instance URL |
| `QDRANT_COLLECTION` | string | Yes | Qdrant collection name |
| `EMBEDDING_MODEL` | string | Yes | Sentence-Transformers model |

*At least one LLM provider key required

---

## 🐛 Troubleshooting

### Connection Issues

**Qdrant Connection Fails**
```
Error: Failed to connect to Qdrant at http://localhost:6333
```
- Verify Qdrant is running: `curl http://localhost:6333/health`
- Check `QDRANT_URL` in `.env`
- Ensure firewall allows port 6333

### API Key Errors

**"Invalid API key" for LLM**
- Verify API keys in `.env`
- Check API key hasn't expired
- Confirm correct provider is selected in `LLM_PROVIDER`

### Memory Issues

**Out of memory during embedding**
- Reduce chunk size in `app/rag/chunking.py`
- Use smaller embedding model in `EMBEDDING_MODEL`
- Process documents in batches

### Slow Retrieval

- Check Qdrant performance: `curl http://localhost:6333/metrics`
- Add indexing on collection metadata
- Optimize chunk size for your use case

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langgraph.ai/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

## 📝 License

[Add your license here]

---

## 🤝 Contributing

[Add contribution guidelines here]

---

## 📧 Support

For questions or issues, please [open an issue on GitHub/contact support]

---

**Last Updated:** May 2026  
**Version:** 0.1.0
