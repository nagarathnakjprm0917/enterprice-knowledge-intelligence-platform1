import os
from pathlib import Path

PROJECT_NAME = "ekip"

# Root directories
ROOT_DIRS = [
    "config",
    "docs",
    "logs",
    "notebooks",
    "uploads",
    ".github/workflows",
    "tests",
    "data/raw",
    "data/processed",
    "data/vector_store",
]

# Python packages inside src/ekip
PACKAGES = [
    "api",
    "config",
    "ingestion",
    "chunking",
    "embeddings",
    "vectorstore",
    "retrieval",
    "llm",
    "memory",
    "prompts",
    "services",
    "models",
    "utils",
    "exceptions",
    "logger",
]

# Root files
ROOT_FILES = [
    "README.md",
    ".gitignore",
    ".env.example",
    "pyproject.toml",
    "app.py",
]

def create_directory(path: Path):
    path.mkdir(parents=True, exist_ok=True)
    print(f"[DIR ] {path}")

def create_file(path: Path):
    if not path.exists():
        path.touch()
        print(f"[FILE] {path}")

def main():

    # Root directories
    for folder in ROOT_DIRS:
        create_directory(Path(folder))

    # src package
    src_path = Path("src") / PROJECT_NAME
    create_directory(src_path)

    create_file(src_path / "__init__.py")

    # Python packages
    for package in PACKAGES:
        package_path = src_path / package
        create_directory(package_path)
        create_file(package_path / "__init__.py")

    # Root files
    for file in ROOT_FILES:
        create_file(Path(file))

if __name__ == "__main__":
    main()