def analyze_code(repo_data):
    prompt = f"""
You are a senior software architect.

Analyze this GitHub project deeply.

Project Name: {repo_data['name']}
Description: {repo_data['description']}
Language: {repo_data['language']}

Code Files:
{repo_data['code']}

Tasks:
1. Tech stack
2. Architecture pattern
3. File structure explanation
4. Data flow
5. Strengths & weaknesses
6. Improvement suggestions
7. Complexity level
8. Architecture diagram (text)
9. Interview explanation
"""

    return call_llm(prompt)