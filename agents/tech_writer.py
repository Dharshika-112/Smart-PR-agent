from utils.llm import call_llm

def generate_readme(analysis):
    prompt = f"""
    Based on this analysis:
    {analysis}

    Generate a professional README.md with:
    - Project Overview
    - Features
    - Installation
    - Usage
    """

    return call_llm(prompt)