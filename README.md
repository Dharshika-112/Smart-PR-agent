# 🤖 Multi-Agent PR Analysis System

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io)
[![CrewAI](https://img.shields.io/badge/crewai-0.30+-purple.svg)](https://crewai.com)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Automatically analyze GitHub repositories with AI-powered multi-agent orchestration**

[Features](#-features) • [Quick Start](#-quick-start) • [Installation](#-installation) • [Documentation](#-documentation)

</div>

---

## 🎯 Overview

An intelligent system that uses **CrewAI** to orchestrate three specialized AI agents that collaborate to:

- 🏗️ **Analyze** repository architecture and code structure
- 📝 **Generate** professional README documentation  
- 📱 **Create** engaging LinkedIn posts and Twitter content
- 💾 **Export** results in multiple formats

Powered by **Groq API** for fast AI inference and **Streamlit** for an intuitive web interface.

---

## ✨ Key Features

### 🤖 Multi-Agent Orchestration
Three specialized AI agents working together:
- **Code Architect** - Deep technical analysis
- **Tech Writer** - Professional documentation
- **Social Manager** - Engaging content creation

### 📊 Comprehensive Analysis
- Technology stack detection
- Architecture pattern recognition
- Code quality assessment
- Improvement suggestions
- Interview preparation points

### 📥 Multiple Export Formats
- Download README as Markdown
- Download README as Text
- Copy to clipboard
- Preview before export

### 🎨 User-Friendly Interface
- Intuitive Streamlit web app
- Dropdown menu navigation
- Real-time analysis progress
- Project information metrics

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Create `.env` file:
```env
GROQ_API_KEY=your_api_key_here
GITHUB_TOKEN=your_token_here
GROQ_MODEL=llama-3.1-8b-instant
```

### 3. Run the Application
```bash
streamlit run app.py
```

### 4. Analyze a Repository
1. Paste GitHub repository URL
2. Click "🚀 Analyze Repository"
3. Select view option from dropdown
4. Download or copy results

---

## 📦 Installation

### System Requirements
- Python 3.8 or higher
- pip package manager
- 2GB RAM minimum
- Internet connection

### Detailed Setup

```bash
# Clone repository
git clone https://github.com/yourusername/project-pr-agent.git
cd project-pr-agent

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
# Edit .env with your API keys

# Run application
streamlit run app.py
```

---

## 📖 Usage Guide

### Web Interface

#### Step 1: Enter Repository URL
```
Paste any GitHub repository URL:
https://github.com/owner/repository-name
```

#### Step 2: Click Analyze
```
Click "🚀 Analyze Repository" button
System will fetch and analyze the code
```

#### Step 3: View Results
Select from dropdown menu:
- 🏗️ Project Documentation
- 📖 README (Markdown)  
- 💾 Download README
- 💼 LinkedIn Post
- 📊 Full Analysis

#### Step 4: Download/Share
```
Download as .md or .txt
Copy content to clipboard
Share on social media
```

### Python API

```python
from crew.crew_setup import run_crew
from utils.github_parser import get_repo_details

# Get repository data
repo_data = get_repo_details("https://github.com/owner/repo")

# Run analysis
results = run_crew(repo_data)

# Access results
print(results)
```

---

## 🏗️ Architecture

### System Flow
```
┌─────────────────────┐
│  GitHub Repository  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────────┐
│  GitHub Parser (PyGithub)       │
│  - Fetch repo details           │
│  - Extract code samples         │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│  CrewAI Orchestration           │
├─────────────────────────────────┤
│                                 │
│ ┌─────────────────────────────┐ │
│ │ Code Architect Agent        │ │
│ │ (Technical Analysis)        │ │
│ └──────────┬──────────────────┘ │
│            │                    │
│ ┌──────────▼──────────────────┐ │
│ │ Tech Writer Agent           │ │
│ │ (Documentation)             │ │
│ └──────────┬──────────────────┘ │
│            │                    │
│ ┌──────────▼──────────────────┐ │
│ │ Social Manager Agent        │ │
│ │ (Content Creation)          │ │
│ └─────────────────────────────┘ │
│                                 │
└──────────┬──────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│  Results Aggregation            │
│  - Architecture Analysis        │
│  - README.md                    │
│  - LinkedIn Post                │
│  - Twitter Thread               │
└─────────────────────────────────┘
```

### Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend** | Streamlit 1.28+ | Web interface |
| **AI Orchestration** | CrewAI 0.30+ | Agent management |
| **LLM** | Groq API | Fast AI inference |
| **Language Model** | LLaMA 3.1 8B | Text generation |
| **GitHub API** | PyGithub 2.1+ | Repository access |
| **Python** | 3.8+ | Core language |

---

## 📁 Project Structure

```
project-pr-agent/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── .env                           # Environment variables
│
├── crew/
│   ├── __init__.py
│   ├── crew_setup.py              # CrewAI orchestration
│   └── tools.py                   # Agent tool definitions
│
├── utils/
│   ├── __init__.py
│   ├── llm.py                     # Groq LLM integration
│   ├── github_parser.py           # GitHub API wrapper
│   └── database.py                # Storage utilities
│
├── agents/
│   ├── code_architect.py
│   ├── tech_writer.py
│   └── social_manager.py
│
└── outputs/
    ├── README.md                  # Generated documentation
    └── project-name/              # Per-project outputs
        ├── analysis.txt
        ├── README.md
        └── metadata.json
```

---

## ⚙️ Configuration

### Environment Variables

```env
# Required
GROQ_API_KEY=your_groq_api_key

# Optional
GITHUB_TOKEN=your_github_token
GROQ_MODEL=llama-3.1-8b-instant
```

### Getting API Keys

**Groq API Key:**
1. Visit https://console.groq.com
2. Sign up or log in
3. Create new API key
4. Copy key to `.env` file

**GitHub Token (Optional):**
1. Go to GitHub Settings > Developer settings
2. Create Personal Access Token
3. Add to `.env` file

---

## 📊 Features Breakdown

### Code Analysis
- ✅ Architecture pattern detection
- ✅ Technology stack identification
- ✅ File structure analysis
- ✅ Data flow mapping
- ✅ Code quality metrics
- ✅ Complexity assessment

### Documentation
- ✅ README generation
- ✅ Installation instructions
- ✅ Usage guide creation
- ✅ API documentation
- ✅ Contributing guidelines
- ✅ License information

### Social Content
- ✅ LinkedIn post generation
- ✅ Twitter thread creation
- ✅ Hashtag optimization
- ✅ Platform-specific formatting
- ✅ Engagement optimization

### Export Options
- ✅ Download as Markdown
- ✅ Download as Text
- ✅ Copy to clipboard
- ✅ Preview before export
- ✅ Multiple format support

---

## 🚨 Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'crewai'`
```bash
pip install --upgrade crewai langchain-groq
```

### Issue: `GROQ_API_KEY not found`
- Verify `.env` file exists in project root
- Check key format is correct
- Restart application after updating `.env`

### Issue: GitHub rate limit exceeded
```bash
# Add GitHub token to .env
GITHUB_TOKEN=ghp_your_token_here
```

### Issue: Slow analysis
- Larger repositories take longer
- Groq API speed depends on load
- Try analysis during off-peak hours

---

## 🔄 Workflow Example

```
Input: https://github.com/langchain-ai/langchain

↓

Fetch Repository Details
├─ Name: langchain
├─ Description: LangChain framework
├─ Language: Python
└─ Code samples: [100+ files]

↓

Multi-Agent Analysis
├─ Code Architect: "This is a modular LLM framework..."
├─ Tech Writer: "Installation: pip install langchain"
└─ Social Manager: "🚀 LangChain makes AI accessible..."

↓

Output Generated
├─ Architecture: Complete technical analysis
├─ README.md: Professional documentation
└─ LinkedIn/Twitter: Engagement-ready content

↓

User Downloads/Shares Results
```

---

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly (`streamlit run app.py`)
5. Commit changes (`git commit -m 'Add amazing feature'`)
6. Push to branch (`git push origin feature/amazing-feature`)
7. Open Pull Request

### Development Guidelines
- Follow PEP 8 color convention
- Add docstrings to functions
- Write self-documenting code
- Test before submitting PR
- Update README for new features

---

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

---

## 🙌 Acknowledgments

Built with:
- [CrewAI](https://crewai.com) - Multi-agent orchestration
- [Groq](https://groq.com) - Fast LLM API
- [Streamlit](https://streamlit.io) - Web framework
- [LangChain](https://langchain.com) - LLM integration
- [PyGithub](https://pygithub.readthedocs.io) - GitHub API

---

## 📞 Support & Contact

- 📧 Email: support@example.com
- 🐛 [Report Issues](https://github.com/issues)
- 💡 [Feature Requests](https://github.com/discussions)
- 📚 [Documentation](./outputs/README.md)

---

<div align="center">

**⭐ Please star this repository if you find it helpful!**

Made with ❤️ using CrewAI and Streamlit

</div>
