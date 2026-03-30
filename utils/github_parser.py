import os
from dotenv import load_dotenv
from github import Github

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

if GITHUB_TOKEN:
    g = Github(GITHUB_TOKEN)
else:
    g = Github()  # Use unauthenticated access (limited rate limit)

def get_repo_details(repo_url):
    """Fetch repository details from GitHub"""
    try:
        repo_name = repo_url.split("github.com/")[1]
        repo = g.get_repo(repo_name)

        contents = repo.get_contents("")

        files_data = {}

        for content in contents:
            if content.type == "file" and content.name.endswith(".py"):
                try:
                    file_content = repo.get_contents(content.path).decoded_content.decode()
                    files_data[content.name] = file_content[:2000]  # limit size
                except:
                    pass

        return {
            "name": repo.name,
            "description": repo.description or "No description available",
            "files": list(files_data.keys()),
            "code": files_data,
            "language": repo.language or "Unknown"
        }
    except Exception as e:
        raise Exception(f"Error fetching repository: {str(e)}")

    