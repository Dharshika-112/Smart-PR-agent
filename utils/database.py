import json
import os
from datetime import datetime

DB_DIR = "outputs"

def init_db():
    """Initialize database directory"""
    if not os.path.exists(DB_DIR):
        os.makedirs(DB_DIR)

def save_project(project_name, analysis, diagram, readme_content):
    """Save project analysis and outputs"""
    project_dir = os.path.join(DB_DIR, project_name.replace("/", "_"))
    
    if not os.path.exists(project_dir):
        os.makedirs(project_dir)
    
    # Save analysis
    with open(os.path.join(project_dir, "analysis.txt"), "w") as f:
        f.write(analysis)
    
    # Save diagram
    with open(os.path.join(project_dir, "diagram.txt"), "w") as f:
        f.write(diagram)
    
    # Save README
    with open(os.path.join(project_dir, "README.md"), "w") as f:
        f.write(readme_content)
    
    # Save metadata
    metadata = {
        "project_name": project_name,
        "generated_at": datetime.now().isoformat(),
        "status": "completed"
    }
    
    with open(os.path.join(project_dir, "metadata.json"), "w") as f:
        json.dump(metadata, f, indent=2)
    
    print(f"✅ Project {project_name} saved successfully")
