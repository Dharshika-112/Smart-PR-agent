# 🤖 Multi-Agent PR Analysis System

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/github-project--pr--agent-black.svg)](https://github.com)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io)

**A powerful multi-agent AI system for analyzing GitHub repositories using CrewAI orchestration**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Architecture](#-architecture) • [Contributing](#-contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Project Structure](#-project-structure)
- [API Reference](#-api-reference)
- [Contributing](#-contributing)
- [License](#-license)

---

## Overview

The **Multi-Agent PR Analysis System** leverages cutting-edge AI to automatically analyze GitHub repositories. It orchestrates three specialized AI agents that work together to provide comprehensive project analysis, professional documentation, and compelling social media content.

### What It Does

✨ **Analyzes** - Deep code architecture analysis using expert AI  
📝 **Generates** - Professional README documentation in markdown  
📱 **Creates** - Engaging LinkedIn posts and Twitter threads  

---

## ✨ Features

### 🏗️ Code Architecture Analysis
- Automatic tech stack identification
- Architectural pattern recognition
- Code structure explanation
- Data flow analysis
- Strengths and weaknesses assessment
- Improvement suggestions
- Complexity level evaluation

### 📝 Professional Documentation
- README generation in markdown format
- Project overview generation
- Installation instructions
- Usage guide creation
- Contributing guidelines
- License information

### 📱 Social Media Content
- LinkedIn post generation
- Twitter thread creation
- Hashtag optimization
- Platform-specific formatting

### 💾 Export & Download
- Download README as `.md` file
- Download README as `.txt` file
- Copy content to clipboard
- Multiple format support

---

## 🏛️ Architecture

### Multi-Agent Orchestration

```
┌─────────────────────────────────────────┐
│      CrewAI Multi-Agent System          │
├─────────────────────────────────────────┤
│                                         │
│  ┌──────────────────────────────────┐  │
│  │  Code Architect Agent            │  │
│  │  - Architecture Analysis         │  │
│  │  - Tech Stack Detection          │  │
│  │  - Pattern Recognition           │  │
│  └──────────────────────────────────┘  │
│                                         │
│  ┌──────────────────────────────────┐  │
│  │  Tech Writer Agent               │  │
│  │  - README Generation             │  │
│  │  - Documentation Creation        │  │
│  │  - Content Formatting            │  │
│  └──────────────────────────────────┘  │
│                                         │
│  ┌──────────────────────────────────┐  │
│  │  Social Manager Agent            │  │
│  │  - LinkedIn Post Creation        │  │
│  │  - Twitter Thread Generation     │  │
│  │  - Engagement Optimization       │  │
│  └──────────────────────────────────┘  │
│                                         │
└─────────────────────────────────────────┘
```

### Tech Stack

- **Language**: Python 3.8+
- **Framework**: Streamlit 1.28+
- **AI Orchestration**: CrewAI 0.30+
- **LLM**: Groq API (LLaMA 3.1)
- **GitHub API**: PyGithub 2.1+
- **Language Model**: LangChain + LangChain-Groq

---

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git
- GitHub token (optional, for increased rate limits)
- Groq API key

### Step 1: Clone the Repository

```bash
cd "c:\Users\dsdha\Agent dev\project-pr-agent"
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
GITHUB_TOKEN=your_github_token_here (optional)
GROQ_MODEL=llama-3.1-8b-instant
```

### Step 4: Verify Installation

```bash
python -m pip list | grep crewai
python -m pip list | grep streamlit
```

---

## 🚀 Quick Start

### Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Basic Usage

1. **Enter Repository URL** - Paste a GitHub repository URL
2. **Click Analyze** - Start the analysis
3. **View Results** - Choose what to display using the dropdown
4. **Download** - Export README in your preferred format

---

## 📖 Usage

### Using the Web Interface

```
1. Enter GitHub Repository URL
   └─ Example: https://github.com/langchain-ai/langchain

2. Click "🚀 Analyze Repository"
   └─ System fetches code and analyzes

3. Select View Option from Dropdown
   ├─ 🏗️ Project Documentation
   ├─ 📖 README (Markdown)
   ├─ 💾 Download README
   ├─ 💼 LinkedIn Post
   └─ 📊 Full Analysis

4. Download or Copy Content
   ├─ Download as README.md
   ├─ Download as README.txt
   └─ Copy to clipboard
```

### Programmatic Usage

```python
from crew.crew_setup import run_crew
from utils.github_parser import get_repo_details

# Fetch repository details
repo_data = get_repo_details("https://github.com/owner/repo")

# Run multi-agent analysis
analysis_result = run_crew(repo_data)

# Process results
print(analysis_result)
```

---

## ⚙️ Configuration

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GROQ_API_KEY` | Yes | - | API key from Groq platform |
| `GITHUB_TOKEN` | No | - | GitHub personal access token |
| `GROQ_MODEL` | No | `llama-3.1-8b-instant` | LLM model to use |

### Agent Configuration

Customize agent behavior in `crew/crew_setup.py`:

```python
code_architect_agent = Agent(
    role="Senior Software Architect",
    goal="Analyze GitHub projects deeply",
    backstory="You are an expert software architect...",
    llm=llm,
    verbose=True,
    allow_delegation=False
)
```

---

## 📁 Project Structure

```
project-pr-agent/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env                        # Environment configuration
│
├── crew/
│   ├── __init__.py
│   ├── crew_setup.py          # CrewAI orchestration logic
│   └── tools.py               # Agent tool definitions
│
├── utils/
│   ├── __init__.py
│   ├── llm.py                 # LLM integration (Groq)
│   ├── github_parser.py       # GitHub API interaction
│   └── database.py            # Output storage
│
├── agents/
│   ├── code_architect.py      # Architecture analysis agent
│   ├── social_manager.py      # Social media content agent
│   └── tech_writer.py         # Documentation agent
│
└── outputs/
    ├── README.md              # Generated documentation
    ├── linkedin.txt           # LinkedIn post content
    └── twitter.txt            # Twitter thread content
```

---

## 🔌 API Reference

### `run_crew(repo_data)`

Executes the multi-agent analysis workflow.

**Parameters:**
```python
repo_data : dict
    Contains repository information:
    - name: str - Repository name
    - description: str - Repository description
    - language: str - Primary language
    - code: dict - Code files content
```

**Returns:**
```python
str : Complete analysis with architecture, README, and social content
```

**Example:**
```python
from crew.crew_setup import run_crew
from utils.github_parser import get_repo_details

repo_data = get_repo_details("https://github.com/owner/repo")
result = run_crew(repo_data)
```

### `get_repo_details(repo_url)`

Fetches repository information from GitHub.

**Parameters:**
```python
repo_url : str
    GitHub repository URL
```

**Returns:**
```python
dict : Repository metadata and code samples
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/project-pr-agent.git
cd project-pr-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt
```

### Making Changes

1. Create a feature branch: `git checkout -b feature/amazing-feature`
2. Make your changes
3. Test thoroughly: `streamlit run app.py`
4. Commit with clear messages: `git commit -m 'Add amazing feature'`
5. Push to branch: `git push origin feature/amazing-feature`
6. Open a Pull Request

### Code Standards

- Follow PEP 8 guidelines
- Add docstrings to functions
- Write readable, self-documenting code
- Test new features before submitting

---

## 📊 Performance & Limits

### Analysis Speed
- Average analysis: 2-5 minutes per repository
- Depends on code size and complexity
- Groq API provides fast LLM inference

### Rate Limits
- GitHub API: 60 requests/hour (auth: 5000/hour)
- Groq API: Based on subscription tier
- Streamlit: No specific limits

---

## 🐛 Troubleshooting

### Common Issues

#### Issue: `ModuleNotFoundError: No module named 'crewai'`
**Solution:**
```bash
pip install crewai langchain-groq
```

#### Issue: `GROQ_API_KEY not loaded`
**Solution:**
- Verify `.env` file exists in project root
- Check API key is correct
- Reload the application

#### Issue: GitHub API rate limit exceeded
**Solution:**
- Add `GITHUB_TOKEN` to `.env` file
- Wait 1 hour for rate limit reset

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Created with ❤️ using [CrewAI](https://crewai.com)
- Powered by [Groq](https://groq.com)
- Built with [Streamlit](https://streamlit.io)
- GitHub integration via [PyGithub](https://pygithub.readthedocs.io)

---

## 📞 Support

For support, open an issue on GitHub or contact the development team.

### Quick Links
- 📖 [Documentation](#)
- 🐛 [Report Issues](#)
- 💡 [Feature Requests](#)
- 💬 [Discussions](#)

---

<div align="center">

**Made with 🚀 by the PR Agent Team**

⭐ If you find this useful, please star the repository!

</div>
