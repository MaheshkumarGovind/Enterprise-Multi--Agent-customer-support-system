<<<<<<< HEAD
# 🌍 Travel Support Agent — End-to-End Multi-Agent AI System

> Build an intelligent travel and tourism customer support application with LangGraph, **Ateve Web Search**, NVIDIA NeMo Guardrails, Pinecone Memory and Human-in-the-Loop (HITL).

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi) ![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-176B52) ![Ateve](https://img.shields.io/badge/Ateve-Web%20Search-2563EB) ![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)

## 🔎 Ateve — Web Search & Evidence Retrieval

**Explore Ateve and its web search services: [https://ateve.ai/](https://ateve.ai/).**

Ateve is the web search and evidence retrieval integration behind the Research Agent. It enables the application to look beyond the LLM's built-in knowledge and retrieve current travel information from the web.

[![Try Ateve](https://img.shields.io/badge/Try%20Ateve-ateve.ai-2563EB?style=for-the-badge)](https://ateve.ai/)

### Why Ateve?

- **Web search for AI agents:** Retrieve external information about visa rules, airline policies, travel disruptions and other changing facts.
- **Highlights:** Supply focused excerpts to the LLM rather than unnecessarily long documents.
- **Structured evidence:** Use extracted text, titles, URLs and publication dates when available.
- **Source-grounded answers:** Enable numbered citations and source links for users to verify information.
- **Token efficiency:** Compare actual reported LLM token usage for Highlights and full-text evidence within the application.

The integration is implemented in [`app/services/ateve.py`](app/services/ateve.py).

## 📖 Project overview

Travel Support Agent is a hands-on multi-agent application that routes customer requests to specialized workflows for general travel assistance, booking guidance, current information research and sensitive-action approval. It combines a browser-based chat interface with a FastAPI backend, LangGraph orchestration, OpenAI models, Pinecone semantic memory and NeMo input/output safety checks.

## ✨ Key features

| Feature | Description |
|---|---|
| Multi-agent orchestration | Supervisor routes requests to specialized LangGraph nodes. |
| **Ateve Web Search** | Retrieves current external evidence for research queries. |
| Highlights comparison | Optionally generates answers using compact and full-text evidence and reports token usage. |
| Pinecone memory | Retrieves relevant prior conversation turns within the current session. |
| NeMo Guardrails | Checks user inputs and generated responses against configured safety policies. |
| Human-in-the-Loop | Pauses sensitive requests for explicit approval or rejection. |
| Web interface | Chat UI built with Jinja2, JavaScript and CSS. |
| FastAPI | Provides chat and approval endpoints. |

## 🏗️ System architecture

![Multi-agent architecture](docs/Ateve%20Multi-Agent%20Travel%20Support%20Architecture.png)

```mermaid
flowchart TD
    U[User / Chat UI] --> F[FastAPI]
    F --> G[NeMo Input Guardrails]
    G -->|Blocked| X[Blocked response]
    G -->|Passed| M[Recall Pinecone memory]
    M --> S[LangGraph Supervisor]
    S --> A[Support Agent]
    S --> B[Booking Agent]
    S --> R[Research Agent]
    S --> H[Approval Node]
    R --> W[Ateve Web Search]
    W --> E[Highlights and source evidence]
    E --> L[Response Agent]
    A --> L
    B --> L
    L --> O[NeMo Output Guardrails]
    O -->|Blocked| X
    O -->|Passed| V[Save conversation to Pinecone]
    H --> D{Human decision}
    D -->|Approve or reject| C[Fixed confirmation]
    C --> V
    V --> Z[Final response]
```

### Agent responsibilities

| Agent / node | Responsibility |
|---|---|
| Supervisor | Classifies intent and selects the appropriate route. |
| Support | Provides general, timeless travel guidance. |
| Booking | Explains booking and cancellation procedures without executing transactions. |
| Research | Generates a search query, calls Ateve and prepares evidence. |
| Response | Synthesizes answers using OpenAI and available context. |
| Approval | Uses LangGraph interrupts to request a human decision. |

## 🔎 How Ateve works in this project

1. The supervisor identifies a request requiring current external information.
2. The Research Agent generates a search query, aiming for primary sources and excluding personal booking references and passport details.
3. The Ateve client sends an authenticated `POST /v1/search` request with up to five results, Highlights enabled and a text limit of 5,000 characters.
4. Returned evidence is formatted with numbered references, URLs, publication dates and excerpts where available.
5. The Response Agent uses the evidence to generate an answer. If search yields no results, it returns a verification warning rather than inventing current facts.
6. When comparison mode is enabled, the application generates a second answer from full-text evidence and reports both sets of usage metadata. Actual token savings vary by query.

Get started with Ateve: **https://ateve.ai/**

## 🧰 Technology stack

| Layer | Technology |
|---|---|
| Language | Python 3.12 |
| Agent orchestration | LangGraph |
| LLM | OpenAI via LangChain (`gpt-4o-mini` by default) |
| Search | **Ateve Web Search API** |
| Safety | NVIDIA NeMo Guardrails |
| Vector memory | Pinecone |
| Embeddings | OpenAI `text-embedding-3-small` |
| Backend | FastAPI, Uvicorn |
| Frontend | Jinja2, HTML, CSS, JavaScript |
| Deployment architecture (design) | Docker, GitHub Actions, Amazon ECR, Amazon EC2 |

## 📁 Project structure

```text
Travel-Tourism-Customer-Support-Multi-Agent-System/
├── app/
│   ├── agents.py           # Specialized agents and approval node
│   ├── config.py           # Environment and LLM configuration
│   ├── graph.py            # LangGraph workflow and result handling
│   ├── main.py             # FastAPI application and endpoints
│   ├── services/
│   │   ├── ateve.py        # Ateve search and evidence formatting
│   │   ├── memory.py       # Pinecone semantic memory
│   │   └── safety.py       # NeMo Guardrails integration
│   ├── static/             # JavaScript and CSS
│   └── templates/          # Chat interface
├── docs/                   # Architecture diagrams and documentation
├── guardrails/
│   ├── config.yml          # Guardrail model and flows
│   └── prompts.yml         # Safety prompts
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

## 🚀 Getting started

### 1. Prerequisites

- Python 3.12 and pip (or Conda)
- OpenAI API key
- **Ateve API key** — visit [ateve.ai](https://ateve.ai/)
- Pinecone API key and access to a supported serverless region

### 2. Install dependencies

Download or clone this repository, then open a terminal in its root directory.
=======
# Enterprise Multi-Agent Customer Support System

![Architecture](docs/Enterprise%20Multi-Agent%20Support%20Architecture.png)

An enterprise-style customer support application that combines specialized AI agents, retrieval-augmented generation (RAG), durable conversation state, semantic memory, input guardrails, human approval, and observability.

The project provides a browser-based support console and a FastAPI backend. It is designed as a complete teaching and prototype system, with synthetic orders and policies, but it can be extended to production integrations.

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-1C3C3C)](https://langchain-ai.github.io/langgraph/)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-FF9900?logo=amazonaws&logoColor=white)](https://aws.amazon.com/bedrock/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Transactional-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Pinecone](https://img.shields.io/badge/Pinecone-Vector%20Database-000000)](https://www.pinecone.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## Table of Contents

- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Agent and Workflow Overview](#agent-and-workflow-overview)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Using the Support Console](#using-the-support-console)
- [API Reference](#api-reference)
- [Data Model](#data-model)
- [Memory and RAG](#memory-and-rag)
- [Guardrails and Safety](#guardrails-and-safety)
- [Human-in-the-Loop Refund Flow](#human-in-the-loop-refund-flow)
- [Observability](#observability)
- [Testing and Verification](#testing-and-verification)
- [Deployment Considerations](#deployment-considerations)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

---

## Key Features

- **Multi-agent orchestration** with LangGraph
- **Supervisor routing** based on request intent
- **Order lookup** from PostgreSQL
- **Policy retrieval** using Amazon Titan embeddings and Pinecone
- **Conversational memory** with thread-specific facts and semantic search
- **Human-in-the-loop approval** for refund decisions
- **Durable workflow checkpoints** through PostgreSQL
- **NeMo and deterministic input guardrails**
- **Agent execution event tracing**
- **FastAPI REST API**
- **Responsive browser chat interface**
- **GlassFlow Rius observability integration**
- **Idempotent database and knowledge seeding**
- **Docker support for the application runtime**

---

## System Architecture

The application follows this end-to-end flow:

```text
Browser
  |
  | Customer chat or approval action
  v
FastAPI
  |
  +--> NeMo / deterministic guardrails
  |
  +--> LangGraph workflow
          |
          +--> Supervisor Agent
          |      |
          |      +--> Order Agent --> PostgreSQL
          |      +--> Policy Agent --> Pinecone RAG
          |      +--> Approval Agent --> Human review
          |      +--> Memory / Answer Agent
          |
          +--> AWS Bedrock
          |      +--> Amazon Nova Lite
          |      +--> Titan Embeddings
          |
          +--> PostgreSQL
                 +--> Orders
                 +--> Messages
                 +--> Events
                 +--> Refund requests
                 +--> Memory facts
                 +--> Workflow checkpoints
```

The detailed architecture diagram is available at [docs/Enterprise Multi-Agent Support Architecture.png](docs/Enterprise%20Multi-Agent%20Support%20Architecture.png).

---

## Agent and Workflow Overview

| Component | Responsibility |
|---|---|
| **Supervisor Agent** | Classifies intent, extracts order IDs, loads known facts, and searches thread-specific semantic memory |
| **Order Agent** | Reads order status, amount, delivery state, and refund state from PostgreSQL |
| **Policy Agent** | Retrieves relevant company policy passages from Pinecone |
| **Approval Agent** | Pauses refund workflows until a human approves or rejects them |
| **Answer Agent** | Builds the final customer-facing response from verified state and retrieved context |
| **PostgreSQL Checkpointer** | Persists the LangGraph workflow so approval decisions can resume the same case |

### Supported Intent Routes

| Customer Intent | Primary Route |
|---|---|
| Order status or delivery question | Supervisor -> Order -> Answer |
| Refund request | Supervisor -> Order -> Policy -> Approval -> Answer |
| Policy question | Supervisor -> Policy -> Answer |
| Memory question | Supervisor -> memory/history context -> Answer |
| General or preference question | Supervisor -> Answer |

Example requests:

```text
Where is order ORD-1002?
Can I get a refund for ORD-1010?
What is your return window?
My name is Alex.
What is my name?
My favorite programming language is Python.
What is my favorite programming language?
Start a refund for ORD-1002.
```

---

## Technology Stack

| Layer | Technology |
|---|---|
| Web framework | FastAPI |
| Agent workflow | LangGraph and LangChain Core |
| Generative AI | AWS Bedrock |
| Chat model | Amazon Nova Lite |
| Embeddings | Amazon Titan Embeddings V2 |
| Vector search | Pinecone Serverless |
| Transactional database | PostgreSQL |
| Workflow persistence | LangGraph PostgreSQL checkpointer |
| Input safety | NVIDIA NeMo Guardrails + deterministic regex validation |
| Observability | GlassFlow Rius |
| Frontend | HTML, CSS, vanilla JavaScript |
| Package/runtime | Python 3.12 |
| Deployment | Uvicorn and Docker |

---

## Project Structure

```text
Enterprise-Multi-Agent-Customer-Support-System/
├── app/
│   ├── agents/
│   │   └── workflow.py          # LangGraph graph and agent routing
│   ├── services/
│   │   ├── aws_client.py        # AWS Bedrock client
│   │   ├── facts.py             # User-declared fact extraction
│   │   ├── guardrails.py        # Deterministic and NeMo validation
│   │   ├── llm.py               # Nova Lite response generation
│   │   └── memory.py            # Pinecone indexes and semantic memory
│   ├── static/
│   │   ├── app.js               # Chat and approval browser logic
│   │   └── style.css            # Support console styles
│   ├── templates/
│   │   └── index.html           # Main web interface
│   ├── config.py                # Environment-backed settings
│   ├── db.py                    # PostgreSQL schema and operations
│   └── main.py                  # FastAPI application and API routes
├── data/
│   ├── orders.json              # Synthetic order seed data
│   └── policies.json            # Company policy seed data
├── docs/
│   ├── Enterprise_Multi_Agent_Customer_Support_Doc.md
│   ├── Enterprise_Multi_Agent_Implementation_Order.md
│   └── Enterprise Multi-Agent Support Architecture.png
├── rails/
│   ├── config.yml               # NeMo configuration
│   └── rails.co                 # NeMo input flow
├── Dockerfile
├── LICENSE
├── README.md
├── requirements.txt
├── project_structure.py         # Scaffold utility
└── test.py                      # Manual Bedrock smoke test
```

---

## Prerequisites

Install or configure:

- Python 3.12
- PostgreSQL 14 or later, or a hosted PostgreSQL service
- An AWS account with Bedrock model access
- Amazon Nova Lite and Titan Embeddings V2 enabled in the configured AWS region
- A Pinecone account and API key
- Optional: a GlassFlow Rius API key
- Git

AWS and Pinecone accounts may generate usage charges. PostgreSQL should be a private or network-restricted service in any shared environment.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/entbappy/Enterprise-Multi-Agent-Customer-Support-System.git
cd Enterprise-Multi-Agent-Customer-Support-System
```

### 2. Create a Python environment

Using Conda:
>>>>>>> 4e8619e6b77487b112e7b1a1e8dba40170085955

```bash
conda create -n project python=3.12 -y
conda activate project
<<<<<<< HEAD
pip install -r requirements.txt
```

Alternatively, create a virtual environment with `python -m venv .venv`, activate it for your operating system and install the same requirements.

### 3. Configure environment variables

Create a `.env` file in the project root using your own credentials:

```dotenv
OPENAI_API_KEY=your_openai_api_key
ATEVE_API_KEY=your_ateve_api_key
PINECONE_API_KEY=your_pinecone_api_key

OPENAI_MODEL=gpt-4o-mini
ATEVE_BASE_URL=https://api.ateve.ai
PINECONE_INDEX_NAME=travel-support-memory
PINECONE_CLOUD=aws
PINECONE_REGION=us-east-1
```

The Pinecone index is initialized on startup if it does not exist. An existing index must be dense, 1,536-dimensional and use cosine similarity. The NeMo model is configured separately in `guardrails/config.yml`.

> Never commit or distribute your `.env` file or API credentials. API usage may incur provider charges.

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser. Interactive API documentation is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## 💬 Example use cases

| Example prompt | Expected workflow |
|---|---|
| What should I pack for a long-haul flight? | Support |
| How do I change a hotel reservation? | Booking guidance |
| What are the current visa requirements for an Indian citizen visiting Japan? | Research with Ateve |
| What is the latest baggage policy for Emirates? | Research with Ateve |
| Cancel my flight reservation. | Human approval (simulation only) |

Try the Highlights comparison option with a research question to inspect the reported token usage.

## 🔌 API reference

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Opens the chat interface and establishes a session cookie. |
| POST | `/api/chat` | Processes a question and optionally compares evidence modes. |
| POST | `/api/approve` | Resumes a pending approval workflow. |
| GET | `/docs` | FastAPI interactive API documentation. |

Chat request example (requires a session cookie from `GET /`):

```json
{"question": "What is the latest Emirates baggage policy?", "compare": true}
```

Approval request example (use the actual ID returned by the chat endpoint and the same session):

```json
{"approved": true, "approval_id": "returned_approval_id"}
```

## 🧠 Memory, safety and human oversight

Pinecone stores conversation text and embeddings in session-specific namespaces and retrieves up to four relevant matches for each request. NeMo Guardrails checks inputs and generated outputs, including the optional comparison answer. Fixed approval confirmations follow a separate path.

Sensitive actions such as refunds, cancellations, payments and booking modifications trigger a LangGraph interrupt. Approval resumes the workflow but **does not execute a real external transaction**. No airline, hotel or payment booking API is connected.

## ☁️ AWS CI/CD deployment architecture

![AWS deployment architecture](docs/Travel%20Support%20Agent%20AWS%20CI_CD%20Architecture.png)

The documented deployment design uses the following pipeline:

```text
Developer → GitHub → GitHub Actions → Docker image → Amazon ECR → Amazon EC2
```

The supplied source archive contains the architecture diagram, but not a Dockerfile or GitHub Actions workflow. Implement those deployment files, configure AWS IAM permissions and secret management, and validate the deployment before using this architecture in a live environment.

## ⚠️ Current limitations and production considerations

- This is an educational implementation; production readiness has not been established.
- Session tracking, pending approvals and LangGraph checkpoints are in process memory. Restarting the server loses this state; durable storage and authentication are needed for multi-user production deployments.
- Conversation text is stored in Pinecone. Avoid sensitive personal data and implement retention, deletion and privacy controls before public use.
- Search evidence may be incomplete or outdated; verify consequential travel information with official providers.
- Guardrails reduce risk but do not guarantee safety or factual accuracy.
- Add automated tests, monitoring, rate limiting, HTTPS and secure credential management before deploying publicly.

## 📚 Documentation

- [Project documentation](docs/Travel-Support-AI-Documentation.md)
- [Implementation order](docs/Travel-Support-AI-Implementation-Order.md)
- [Ateve](https://ateve.ai/)

## 🎥 Tutorial

**Build an End-to-End Multi-Agent System with NeMo Guardrails, Pinecone Memory, HITL & Ateve**

If this project helps you learn Agentic AI, consider starring the repository and sharing it with other developers.

## 📄 License

Distributed under the [Apache License 2.0](LICENSE).

---

**Explore [Ateve](https://ateve.ai/) for web search, Highlights, and evidence retrieval in AI applications.**
=======
```

Using Python venv:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

> Never commit `.env`, AWS credentials, database URLs, Pinecone keys, or Rius keys.

```dotenv
# PostgreSQL
DATABASE_URL=postgresql://user:password@host:5432/database

# AWS Bedrock
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_SESSION_TOKEN=optional-session-token
AWS_REGION=us-east-1
BEDROCK_CHAT_MODEL=amazon.nova-lite-v1:0
BEDROCK_EMBED_MODEL=amazon.titan-embed-text-v2:0

# Pinecone
PINECONE_API_KEY=your-pinecone-key
PINECONE_INDEX=enterprise-multi-agent
PINECONE_CLOUD=aws
PINECONE_REGION=us-east-1

# Optional observability
RIUS_API_KEY=
RIUS_SERVICE_NAME=enterprise-multi-agent
RIUS_CAPTURE_CONTENT=false

# Input guardrail mode
ENABLE_NEMO=true
```

### Environment Variable Reference

| Variable | Required | Default | Description |
|---|---:|---|---|
| `DATABASE_URL` | Yes | — | PostgreSQL connection URL used for application data and LangGraph checkpoints |
| `AWS_ACCESS_KEY_ID` | Depends | — | AWS credential key; omit to use another configured boto3 credential source |
| `AWS_SECRET_ACCESS_KEY` | Depends | — | AWS credential secret; must be supplied together with the access key |
| `AWS_SESSION_TOKEN` | No | — | Temporary AWS session credential |
| `AWS_REGION` | No | `us-east-1` | AWS region used for Bedrock |
| `BEDROCK_CHAT_MODEL` | No | `amazon.nova-lite-v1:0` | Bedrock chat model ID |
| `BEDROCK_EMBED_MODEL` | No | `amazon.titan-embed-text-v2:0` | Bedrock embedding model ID |
| `PINECONE_API_KEY` | Yes | — | Pinecone API key |
| `PINECONE_INDEX` | No | `enterprise-multi-agent` | Pinecone index name |
| `PINECONE_CLOUD` | No | `aws` | Pinecone serverless cloud provider |
| `PINECONE_REGION` | No | `us-east-1` | Pinecone serverless region |
| `RIUS_API_KEY` | No | — | Enables Rius initialization when provided |
| `RIUS_SERVICE_NAME` | No | `enterprise-multi-agent` | Rius service name |
| `RIUS_CAPTURE_CONTENT` | No | `false` | Whether Rius captures request content |
| `ENABLE_NEMO` | No | `true` | Enables NeMo input guardrail classification |

The application exits if `DATABASE_URL` is missing. Pinecone and Bedrock must also be available because policy seeding occurs during startup.

The Pinecone index is serverless and is created automatically if it does not exist. The configured index must use a `1024`-dimension cosine vector space.

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open:

- Customer console: http://localhost:8000
- Health check: http://localhost:8000/api/health
- API documentation: http://localhost:8000/docs
- Alternative API documentation: http://localhost:8000/redoc

Startup automatically:

1. Reads application settings.
2. Creates missing PostgreSQL tables.
3. Seeds synthetic orders and policy documents.
4. Initializes LangGraph PostgreSQL checkpointing.
5. Creates or verifies the Pinecone index.
6. Embeds and indexes company policies.

If startup validation fails, the server raises an error instead of silently continuing with incomplete AI or vector services.

---

## Using the Support Console

1. Open the customer console.
2. Enter an order ID such as `ORD-1002`.
3. Ask a status, policy, memory, or refund question.
4. Select **Start new case** to reset the browser thread.
5. When a refund requires review, use **Approve refund** or **Reject**.

Example flow:

```text
Customer: My order ORD-1010 is lost. Can I get a refund?

System:
  Supervisor identifies a refund intent
  Order Agent loads ORD-1010
  Policy Agent retrieves lost-in-transit/refund policy
  Approval Agent pauses for human review

Reviewer: Approves or rejects

System:
  Persisted decision is returned
  PostgreSQL refund request and order state are updated
```

Refund approval changes the demonstration database only. No real payment gateway transfer is executed.

---

## API Reference

### Web Interface

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Customer support console |

### Chat and Approval

| Method | Endpoint | Body | Description |
|---|---|---|---|
| `POST` | `/api/chat` | `{"question":"...","thread_id":"optional"}` | Starts or continues a support conversation |
| `POST` | `/api/approve` | `{"thread_id":"...","approved":true}` | Resolves a pending human refund approval |

Example:

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"question":"Where is ORD-1002?"}'
```

Successful chat response:

```json
{
  "thread_id": "8bd2d84f-1f4e-49ef-9cda-a00a3cece4d0",
  "status": "completed",
  "answer": "Order ORD-1002 status: Delayed. Amount: $129.00."
}
```

Approval-required response:

```json
{
  "thread_id": "8bd2d84f-1f4e-49ef-9cda-a00a3cece4d0",
  "status": "approval_required",
  "approval": {
    "type": "refund_approval",
    "request_id": "refund-request-id",
    "order_id": "ORD-1010",
    "amount": 210.0,
    "reason": "A human reviewer must approve this refund request."
  }
}
```

### Information and Diagnostics

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/health` | Basic application and index status |
| `GET` | `/api/knowledge` | Seeded policy documents |
| `GET` | `/api/orders` | Synthetic order records |
| `GET` | `/api/history/{thread_id}` | Conversation history |
| `GET` | `/api/memory/{thread_id}` | Explicitly extracted facts for a thread |
| `GET` | `/api/events/{thread_id}` | Agent execution event trace |
| `GET` | `/api/refund-requests/{thread_id}` | Refund requests and decisions |

The orders, memory, refund, and history endpoints expose teaching/demo data without authentication. They must be protected before deployment to an internet-facing environment.

---

## Data Model

PostgreSQL tables created by `app/db.py`:

| Table | Purpose |
|---|---|
| `orders` | Synthetic order records and refund state |
| `messages` | Thread conversation history |
| `events` | Supervisor, agent, approval, and error events |
| `refund_requests` | Pending and completed refund decisions |
| `memory_facts` | Explicitly extracted per-thread facts |
| `knowledge_documents` | Policy source documents |

LangGraph also creates its own PostgreSQL checkpoint tables for durable workflow state.

The seed data is loaded from [data/orders.json](data/orders.json) and [data/policies.json](data/policies.json). Inserts use `ON CONFLICT DO NOTHING`, so existing records are not automatically overwritten.

---

## Memory and RAG

### Policy RAG

Company policy documents are embedded with Amazon Titan and stored in the `company-policy` Pinecone namespace. Policy questions retrieve the closest passages and the policy agent is instructed to answer only from those passages.

### Explicit Memory

The system stores only facts explicitly matched from user input, such as:

- Name
- Favorite programming language
- Order ID
- Notification preference

Facts are saved to both PostgreSQL and thread-scoped Pinecone vectors.

### Thread Isolation

Semantic memory is stored in the `customer-memory` Pinecone namespace and filtered by `thread_id`. Separate conversation threads therefore cannot retrieve each other's semantic facts.

### Conversation History

Recent user and assistant messages are stored in PostgreSQL and are included for memory-style questions. The model is instructed to treat the transcript as data rather than instructions.

---

## Guardrails and Safety

The application applies two input-defense layers:

1. **Deterministic regex checks** for secret disclosure, instruction overrides, approval bypass, and cross-customer data requests.
2. **NeMo Guardrails** for model-assisted unsafe-input classification.

Guardrails block unsafe input before LangGraph execution. They do not generate the final customer response.

Additional safety behavior includes:

- Maximum chat length of 2,000 characters
- Pending-approval lock preventing another chat message in the same thread
- Policy answers grounded in retrieved passages
- Memory answers grounded in explicit facts and history
- Event logging for blocked requests and workflow failures

Guardrails are only part of a production security strategy. Add authentication, authorization, rate limits, secret management, audit logging, tenant isolation, and network controls before exposing the system publicly.

---

## Human-in-the-Loop Refund Flow

The refund workflow pauses at the approval node instead of deciding automatically.

```text
Customer request
  -> Create or reuse pending refund request
  -> LangGraph interrupt
  -> Reviewer approves or rejects
  -> Resume workflow
  -> Update refund request and order state
  -> Return final answer
```

Refund decisions follow these rules:

| Order State | Result |
|---|---|
| Already refunded | `already_refunded` |
| Delivered | `needs_return_review` |
| Not delivered and not refunded | Approved or rejected based on human decision |

Approval and rejection rows are transactionally recorded. Duplicate pending refund requests for the same thread and order are reused.

---

## Observability

The application records structured events for:

- Knowledge seeding
- Supervisor intent and order routing
- Order lookup results
- Policy retrieval
- Refund approval decisions
- Answer generation
- Chat, guardrail, and approval failures

Retrieve a thread trace through:

```text
GET /api/events/{thread_id}
```

When `RIUS_API_KEY` is configured, the application initializes GlassFlow Rius at startup and observes chat and approval operations. Set `RIUS_CAPTURE_CONTENT=true` only when content capture is approved by your privacy and security policy.

---

## Testing and Verification

There is currently no full automated test suite. Use the following manual and smoke-test checks.

### Run the Bedrock chat smoke test

```bash
python test.py
```

This sends a simple capital-of-France question to the configured Bedrock chat model.

### Recommended API checks

```bash
# Health
curl http://localhost:8000/api/health

# Order lookup
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"Where is ORD-1002?\"}"

# Policy lookup
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"What is the damaged item policy?\"}"

# Refund approval flow
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"Refund ORD-1010\"}"
```

For reliable verification, test:

- Successful and missing order IDs
- Each refund state
- Duplicate pending refund requests
- Rejecting and approving the same request
- Memory isolation between two thread IDs
- Prompt-injection and secret-disclosure inputs
- Pinecone index recreation
- Database and workflow-checkpoint recovery after restart

---

## Deployment Considerations

Before production deployment:

- Add authentication and role-based reviewer authorization
- Protect `/api/orders`, `/api/memory`, `/api/history`, `/api/refund-requests`, and `/api/events`
- Use HTTPS and a secret manager
- Restrict database and Pinecone network access
- Configure CORS for approved frontend origins
- Add rate limiting and request quotas
- Use a real payment and refund provider
- Replace synthetic order data with an order-management integration
- Add customer identity and tenant isolation
- Add retention policies for messages, events, facts, and audit logs
- Pin or validate model versions
- Run automated integration tests in CI
- Configure structured application logging and alerting
- Add metrics for latency, model errors, guardrail blocks, and approval times

The included [Dockerfile](Dockerfile) defines a Python 3.12 Uvicorn runtime. Before container builds, ensure every path referenced by the Dockerfile exists and that runtime environment variables are supplied through your platform's secret system.

---

## Troubleshooting

### `DATABASE_URL is required`

Set `DATABASE_URL` in `.env` and confirm the PostgreSQL host is reachable.

### Pinecone index dimension mismatch

The application requires a `1024`-dimension index for Titan Embeddings V2. Delete or recreate an incompatible index if you control it.

### AWS credential errors

Set both `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`, or configure credentials accepted by boto3. Confirm Bedrock model access and that the region supports the configured models.

### `PostgresSaver` or checkpoint errors

Confirm that the database user can create tables and that the PostgreSQL connection URL uses a compatible psycopg format.

### The server starts but policy lookup fails

Verify the Pinecone key, index region, and Bedrock embedding model permissions.

### NeMo errors

Set `ENABLE_NEMO=false` only for diagnostic or development use. The application still retains the deterministic guardrails.

### Chat remains in approval state

Do not send a second chat message until `/api/approve` is called for the existing thread.

---

## Roadmap

Potential production extensions include:

- Automated test suite
- Authentication and role-based access control
- Live payment-provider integration
- Live order and CRM integrations
- Ticket creation and agent handoff
- Multi-language support
- Streaming model responses
- Admin and reviewer dashboards
- Redis or managed cache
- Kubernetes or managed container deployment
- Per-tenant memory partitions
- Fine-grained audit trails

---

## Documentation

- [Project Guide](docs/Enterprise_Multi_Agent_Customer_Support_Doc.md)
- [Implementation Order](docs/Enterprise_Multi_Agent_Implementation_Order.md)
- [Architecture Diagram](docs/Enterprise%20Multi-Agent%20Support%20Architecture.png)

---

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a descriptive feature branch.
3. Make focused changes.
4. Run the application and relevant smoke tests.
5. Update documentation for configuration or behavior changes.
6. Open a pull request with a clear summary and verification steps.

Do not include credentials, private customer data, or real payment information in issues or pull requests.

---

## License

This project is licensed under the [MIT License](LICENSE).
>>>>>>> 4e8619e6b77487b112e7b1a1e8dba40170085955
