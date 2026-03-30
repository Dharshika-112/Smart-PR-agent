from utils.llm import call_llm

def AnalyzeCodeTool(repo_data):
    """Analyze code repository and provide architectural insights"""
    prompt = f"""
You are a senior software architect.

Analyze this GitHub project deeply.

Project Name: {repo_data['name']}
Description: {repo_data['description']}
Language: {repo_data['language']}

Code Files:
{repo_data.get('code', 'N/A')}

Provide detailed analysis on:
1. Tech stack
2. Architecture pattern
3. File structure explanation
4. Data flow
5. Strengths & weaknesses
6. Improvement suggestions
7. Complexity level
8. Architecture diagram (text format)
9. Interview explanation points
"""
    return call_llm(prompt)


def GenerateREADMETool(analysis):
    """Generate professional README based on code analysis"""
    prompt = f"""
Based on this analysis:
{analysis}

Generate a professional README.md with:
- Project Overview
- Features
- Installation
- Usage
- Architecture
- Contributing
- License

Format the output as markdown."""
    return call_llm(prompt)


def GenerateSocialPosts(analysis):
    """Generate social media content (LinkedIn and Twitter)"""
    linkedin_prompt = f"""
Create a professional LinkedIn post (150-300 words) for this project analysis:
{analysis}

Focus on: innovation, technical insights, and professional value."""

    twitter_prompt = f"""
Create a Twitter thread (5-7 tweets) for this project:
{analysis}

Make each tweet engaging, informative, and with proper hashtags."""

    linkedin_post = call_llm(linkedin_prompt)
    twitter_posts = call_llm(twitter_prompt)
    
    return {
        "linkedin": linkedin_post,
        "twitter": twitter_posts
    }

