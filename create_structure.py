from pathlib import Path

#project folders 
folders = [
    "app",
    "app/templates",
    "app/static/css",
    "app/static/js",
    "worker",
    "Infra",
    "scripts",
    "docs"
]

files = [
    # Root files
    "requirements.txt",
    ".env",
    ".env.example",
    ".gitignore",
    "README.md",

    #Backend files
    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/db.py",
    "app/aws.py",
    "app/vector.py",
    "app/rag.py",
    "app/memory.py",
    "app/guardrails.py",
    "app/graph.py",
    "app/observability.py",

    #Front end files
    "app/templates/index.html",
    "app/static/css/style.css",
    "app/static/js/script.js",

    # Document Ingestion files
    "worker/__init__.py",
    "worker/ingest.py",

    #database files
    "Infra/schema.sql",
    "scripts/init_db.py",

    #Documnetation files
    "docs/SETUP.md",
   

]

def create_structure():
    for folder in folders:
        Path(folder).mkdir(parents=True, exist_ok=True)

    for file in files:
        path = Path(file)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)

    print(f"Project structure created successfully")
    print(f"Folders created: {len(folders)}")
    print(f"Files created: {len(files)}")

if __name__ == "__main__":
    create_structure()
