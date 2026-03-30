from crewai import Agent, Task, Crew
from utils.llm import create_groq_llm, call_llm
import re

def extract_diagram(text):
    """Extract architecture diagram from text"""
    if "```" in text:
        match = re.search(r"```\n(.*?)\n```", text, re.DOTALL)
        if match:
            return match.group(1)
    return "No diagram generated"


def generate_interview_questions(repo_data):
    """Generate interview questions about the project"""
    prompt = f"""
Based on this project analysis, generate 5 technical interview questions (both general and deep):

Project: {repo_data['name']}
Description: {repo_data['description']}
Language: {repo_data['language']}

Generate questions that test:
1. General understanding of the project
2. Deep coding knowledge
3. Architecture decisions
4. Problem-solving ability
5. Best practices

Format as:
Question 1: [question here]
Question 2: [question here]
etc...
"""
    return call_llm(prompt)


def generate_linkedin_post(analysis):
    """Generate proper LinkedIn post from project analysis"""
    prompt = f"""
Create a professional LinkedIn post (200-300 words) promoting this project analysis:

{analysis[:500]}

Make it engaging with:
- Strong opening hook
- Key insights
- Call to action
- Relevant hashtags
- Professional tone
"""
    return call_llm(prompt)


def run_crew(repo_data):
    """Run the multi-agent orchestration with CrewAI"""
    
    try:
        # Initialize the LLM
        llm = create_groq_llm()
        
        # Create specialized agents
        code_architect_agent = Agent(
            role="Senior Software Architect",
            goal="Analyze GitHub projects and provide architecture insights",
            backstory="Expert software architect with 15+ years of experience",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )
        
        tech_writer_agent = Agent(
            role="Technical Documentation Expert",
            goal="Create clear professional documentation",
            backstory="Skilled technical writer who explains complex topics simply",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )
        
        social_manager_agent = Agent(
            role="Social Media Manager",
            goal="Create engaging social media content",
            backstory="Creative expert specializing in technology content",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )
        
        interview_agent = Agent(
            role="Technical Interview Coach",
            goal="Generate thoughtful interview questions about the project",
            backstory="Experienced interviewer who crafts questions to test understanding",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )
        
        # Create tasks
        analyze_code_task = Task(
            description=f"""Analyze this project:
            Name: {repo_data['name']}
            Description: {repo_data['description']}
            Language: {repo_data['language']}
            
            Provide analysis on tech stack, architecture, strengths, and improvements.""",
            agent=code_architect_agent,
            expected_output="Architecture analysis"
        )
        
        generate_readme_task = Task(
            description=f"""Create professional README for {repo_data['name']}""",
            agent=tech_writer_agent,
            expected_output="README in markdown format"
        )
        
        generate_social_task = Task(
            description=f"""Create LinkedIn post for {repo_data['name']}""",
            agent=social_manager_agent,
            expected_output="LinkedIn post content"
        )
        
        generate_interview_task = Task(
            description=f"""Generate 5 interview questions for {repo_data['name']} project""",
            agent=interview_agent,
            expected_output="Interview questions"
        )
        
        # Create crew
        crew = Crew(
            agents=[code_architect_agent, tech_writer_agent, social_manager_agent, interview_agent],
            tasks=[analyze_code_task, generate_readme_task, generate_social_task, generate_interview_task],
            verbose=True
        )
        
        # Execute
        result = crew.kickoff()
        return str(result)
    
    except Exception as e:
        print(f"CrewAI Error: {str(e)}")
        return run_sequential_analysis(repo_data)


def run_sequential_analysis(repo_data):
    """Fallback sequential analysis with guaranteed content"""
    
    print(f"Running sequential analysis for {repo_data.get('name', 'Unknown')}")
    
    # Architecture analysis
    arch_prompt = f"""
Analyze this GitHub project ARCHITECTURE and DESIGN:

Project: {repo_data.get('name', 'Unknown')}
Description: {repo_data.get('description', 'No description')}
Language: {repo_data.get('language', 'Unknown')}
Repository URL: {repo_data.get('url', 'Unknown')}

Provide detailed analysis of:
1. Technology Stack
2. Architecture Pattern
3. Key Components
4. Strengths
5. Areas for Improvement
6. Best Practices Applied

Be comprehensive and technical.
"""
    
    try:
        arch_analysis = call_llm(arch_prompt)
    except Exception as e:
        arch_analysis = f"Architecture analysis generation failed: {str(e)}"
    
    # README generation
    readme_prompt = f"""
Create a PROFESSIONAL README.md for this GitHub project:

Project: {repo_data.get('name', 'Unknown')}
Description: {repo_data.get('description', 'No description')}
Language: {repo_data.get('language', 'Unknown')}

Include these sections:
1. Project Name & Description
2. Features
3. Installation Instructions
4. Quick Start / Usage
5. Prerequisites
6. Configuration
7. Contributing Guidelines
8. License Information

Write in clear, professional markdown format.
"""
    
    try:
        readme = call_llm(readme_prompt)
    except Exception as e:
        readme = f"README generation failed: {str(e)}"
    
    # LinkedIn post
    try:
        linkedin_post = generate_linkedin_post(arch_analysis)
    except Exception as e:
        linkedin_post = f"LinkedIn post generation failed: {str(e)}"
    
    # Interview questions
    try:
        interview_qs = generate_interview_questions(repo_data)
    except Exception as e:
        interview_qs = f"Interview questions generation failed: {str(e)}"
    
    # Combine with clear markers
    combined = f"""=== ARCHITECTURE ANALYSIS ===
{arch_analysis}

=== README ===
{readme}

=== LINKEDIN POST ===
{linkedin_post}

=== INTERVIEW QUESTIONS ===
{interview_qs}
"""
    
    return combined


def orchestrate_agents(repo_data):
    """Alternative orchestration method"""
    return run_crew(repo_data)

