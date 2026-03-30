import os
import requests
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def call_llm(prompt):

    if not GROQ_API_KEY:
        return "❌ ERROR: GROQ_API_KEY not loaded. Check your .env file."

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

    data = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(url, headers=headers, json=data)

    print("STATUS:", response.status_code)
    print("RAW RESPONSE:", response.text)

    try:
        res_json = response.json()
        return res_json['choices'][0]['message']['content']
    except Exception:
        return f"❌ API Error: {response.text}"


def create_groq_llm():
    """Create Groq LLM instance for CrewAI"""
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not set in environment variables")
    
    MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
    
    # Initialize ChatGroq for CrewAI
    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL,
        temperature=0.7,
        max_tokens=2048
    )
    return llm
