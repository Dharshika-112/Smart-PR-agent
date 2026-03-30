# Multi-Agent GitHub Analysis System - Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                     STREAMLIT WEB INTERFACE                         │
│                        (app.py - Main UI)                           │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                    ┌────────────┼────────────┐
                    │            │            │
        ┌───────────▼──┐  ┌──────▼────────┐  ┌──────▼──────────┐
        │   GitHub API │  │   CrewAI      │  │   Twilio API   │
        │  (PyGithub)  │  │  Orchestration│  │  (WhatsApp)    │
        └──────────────┘  └───────┬────────┘  └────────────────┘
                                  │
                    ┌─────────────┴──────────────┐
                    │                            │
         ┌──────────▼─────────────┐  ┌──────────▼──────────┐
         │  4 Specialized Agents  │  │  LLM Integration    │
         │  (CrewAI Framework)    │  │  (Groq - Llama 3.1) │
         └──────────┬─────────────┘  └─────────────────────┘
                    │
        ┌───────────┴───────────────────┬──────────────┐
        │                               │              │
   ┌────▼─────┐  ┌──────────┐  ┌────────▼──┐  ┌──────▼───┐
   │  Archi    │  │   Tech   │  │  Social   │  │Interview │
   │ tecture   │  │  Writer  │  │ Manager   │  │  Coach   │
   │  Agent    │  │  Agent   │  │  Agent    │  │  Agent   │
   └──────────┘  └──────────┘  └───────────┘  └──────────┘
```

## Project Structure

```
project-pr-agent/
│
├── app.py                          # Main Streamlit application
│                                   # - UI with 5 dropdown views
│                                   # - Session state management
│                                   # - Content extraction functions
│
├── crew/
│   └── crew_setup.py              # CrewAI multi-agent orchestration
│                                   # - 4 specialized AI agents
│                                   # - run_crew() - main orchestrator
│                                   # - run_sequential_analysis() - fallback
│                                   # - generate_linkedin_post()
│                                   # - generate_interview_questions()
│
├── agents/
│   ├── code_architect.py           # Architecture analysis scripts
│   ├── social_manager.py           # Social media content
│   └── tech_writer.py              # Documentation generation
│
├── utils/
│   ├── github_parser.py            # GitHub API integration
│   │                               # - get_repo_details()
│   ├── llm.py                      # LLM integration (Groq)
│   │                               # - create_groq_llm()
│   │                               # - call_llm()
│   ├── whatsapp.py                 # Twilio WhatsApp integration
│   │                               # - send_whatsapp_message()
│   │                               # - send_interview_questions()
│   ├── database.py                 # Project data persistence
│   └── __pycache__/
│
├── outputs/
│   ├── README.md                   # Generated documentation
│   ├── linkedin.txt                # Generated LinkedIn posts
│   ├── twitter.txt                 # Generated tweets
│   └── Medicinal-Plant-Image-Generator/
│
├── .env                            # Environment credentials
│                                   # - GROQ_API_KEY
│                                   # - GITHUB_TOKEN
│                                   # - TWILIO_ACCOUNT_SID
│                                   # - TWILIO_AUTH_TOKEN
│
├── README.md                       # Main documentation
├── requirements.txt                # Python dependencies
└── __pycache__/
```

## Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INPUT                                  │
│                    (GitHub Repo URL)                                │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │  get_repo_details()    │
                    │  (GitHub API)          │
                    └────────┬───────────────┘
                             │
                    ┌────────▼──────────────┐
                    │   repo_data Dict      │
                    │  - name               │
                    │  - description        │
                    │  - language           │
                    │  - code files         │
                    │  - url                │
                    └────────┬──────────────┘
                             │
                ┌────────────┴────────────┐
                │   run_crew()            │
                │   (CrewAI Orchestration)│
                └────────────┬────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
   ┌─────────┐          ┌─────────┐         ┌──────────┐
   │Architecture│        │ README  │         │LinkedIn  │
   │ Analysis   │        │Content  │         │ Post     │
   └─────────┘          └─────────┘         └──────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                    ┌────────▼────────┐
                    │ Combined Output │
                    │ with === Markers│
                    └────────┬────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
   ┌──────────┐         ┌─────────┐        ┌──────────┐
   │ Display  │         │Download │        │Interview │
   │  in UI   │         │ Files   │        │Questions │
   │ (Markdown)         │ MD/TXT  │        │+ WhatsApp│
   └──────────┘         └─────────┘        └──────────┘
```

## Component Interaction Flow

```
STREAMLIT APP (app.py)
│
├─ Initialize Session State
│  └─ analysis_results
│  └─ repo_data
│  └─ show_results
│
├─ User Input
│  └─ GitHub URL from sidebar
│
├─ Analyze Button Click
│  │
│  ├─ get_repo_details(url)
│  │  └─ Returns: repo_data
│  │
│  ├─ run_crew(repo_data)
│  │  │
│  │  ├─ create_groq_llm()
│  │  │  └─ Initialize ChatGroq
│  │  │
│  │  ├─ Create 4 Agents
│  │  │  ├─ Code Architect Agent
│  │  │  ├─ Tech Writer Agent
│  │  │  ├─ Social Manager Agent
│  │  │  └─ Interview Coach Agent
│  │  │
│  │  ├─ Create 4 Tasks
│  │  │  ├─ Analyze Code Task
│  │  │  ├─ Generate README Task
│  │  │  ├─ Generate LinkedIn Task
│  │  │  └─ Generate Interview Q Task
│  │  │
│  │  ├─ Crew.kickoff()
│  │  │  └─ On Success: Return results
│  │  │  └─ On Error: run_sequential_analysis()
│  │  │
│  │  └─ Sequential Fallback
│  │     ├─ call_llm() - Architecture
│  │     ├─ call_llm() - README
│  │     ├─ generate_linkedin_post()
│  │     └─ generate_interview_questions()
│  │
│  └─ Store in session_state.analysis_results
│
└─ Display Results (5 Views)
   │
   ├─ View 1: Project Documentation
   │  └─ extract_section("ARCHITECTURE ANALYSIS")
   │
   ├─ View 2: README (Markdown)
   │  ├─ extract_section("README")
   │  └─ Download buttons (MD/TXT)
   │
   ├─ View 3: LinkedIn Post
   │  ├─ extract_section("LINKEDIN POST")
   │  └─ Copy to clipboard button
   │
   ├─ View 4: Interview Questions
   │  ├─ extract_section("INTERVIEW QUESTIONS")
   │  ├─ WhatsApp phone input
   │  └─ send_interview_questions(phone)
   │     └─ Twilio WhatsApp API
   │
   └─ View 5: Full Report
      └─ Display complete analysis_results
```

## Technology Stack

```
Frontend:
├─ Streamlit 1.28+
│  ├─ Session state management
│  ├─ Dropdown menu selections
│  ├─ Download buttons
│  ├─ Text input fields
│  └─ Spinner/message displays

Backend:
├─ CrewAI 0.30+
│  ├─ Agent orchestration framework
│  ├─ Task management
│  └─ Crew coordination
├─ PyGithub 2.1+
│  ├─ GitHub API wrapper
│  └─ Repository data fetching
├─ LangChain 0.1+
│  ├─ LLM abstractions
│  └─ Prompt templates

LLM Services:
├─ Groq API
│  ├─ Model: LLaMA 3.1 8B Instant
│  └─ Fast inference
├─ Twilio 9.0+
│  ├─ WhatsApp messaging
│  └─ SMS gateway

Database:
├─ SQLite (utils/database.py)
│  └─ Project data caching

Environment:
├─ Python 3.8+
├─ .env file for credentials
└─ pip package manager
```

## API Integration Points

```
1. GitHub API (PyGithub)
   ├─ Endpoint: api.github.com
   ├─ Auth: GITHUB_TOKEN
   └─ Data: Repository details, code files

2. Groq API (LangChain-Groq)
   ├─ Endpoint: api.groq.com
   ├─ Auth: GROQ_API_KEY
   ├─ Model: llama-3.1-8b-instant
   └─ Purpose: AI inference for analysis

3. Twilio API
   ├─ Endpoint: api.twilio.com
   ├─ Auth: ACCOUNT_SID + AUTH_TOKEN
   ├─ Service: WhatsApp Sandbox
   └─ Purpose: Interview questions via WhatsApp
```

## Error Handling Strategy

```
Tier 1: CrewAI Execution
├─ Try: crew.kickoff()
└─ Catch: Fall back to sequential analysis

Tier 2: Sequential Analysis
├─ try/except for each LLM call
├─ Generate_linkedin_post()
├─ Generate_interview_questions()
└─ Combine with fallback values

Tier 3: UI Display
├─ extract_section() returns None
├─ Display warning message
└─ Show available content or generate on-demand

Tier 4: Download/WhatsApp
├─ Check for None values
├─ Provide user-friendly error messages
└─ Fallback to "No content generated"
```

## Session State Management

```
st.session_state:
├─ analysis_results (str)
│  └─ Combined output from CrewAI
├─ repo_data (dict)
│  └─ Repository information
├─ show_results (bool)
│  └─ Toggle results display
└─ whatsapp_number (str)
   └─ User's WhatsApp number for saves
```

## Deployment Architecture

```
Local Development:
├─ Streamlit server: localhost:8501
├─ Python environment: venv/conda
├─ .env file: Local credentials
└─ Database: .sqlite file

Production Ready:
├─ Docker containerization possible
├─ Environment variables via secrets
├─ Cloud deployment (Streamlit Cloud, AWS, GCP)
└─ Database: PostgreSQL/MySQL option
```

## Key Integration Points

1. **User → Streamlit**: Web interface for input/output
2. **Streamlit → GitHub**: Repository data fetching
3. **Streamlit → CrewAI**: Multi-agent orchestration
4. **CrewAI → Groq**: LLM inference for analysis
5. **CrewAI Agents → LLM**: Individual task processing
6. **App → Twilio**: WhatsApp message delivery
7. **App → Database**: Data persistence/caching

This architecture enables a scalable, modular system for intelligent GitHub repository analysis with AI-powered insights, documentation generation, and communication capabilities.
