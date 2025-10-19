import os
from app.core.utils import read_file_safe

def detect_stack_by_files(path: str):
    files = os.listdir(path) if os.path.exists(path) else []
    if "package.json" in files:
        return "Node.js"
    if "requirements.txt" in files or any(f.endswith(".py") for f in files):
        return "Python"
    if "pom.xml" in files or any(f.endswith(".java") for f in files):
        return "Java"
    return "Unknown"

def analyze_project(path: str):
    if not os.path.exists(path):
        return {"error": "path_not_found"}
    stack = detect_stack_by_files(path)
    # read sample files
    pk = read_file_safe(os.path.join(path, "package.json"))
    readme = read_file_safe(os.path.join(path, "README.md"))
    return {"path": path, "detected_stack": stack, "package_json": pk[:2000], "readme_preview": readme[:500]}
