import os
import json
from app.llm.openai_client import get_completion
from app.services.analyzer_service import detect_stack_by_files
from app.core.utils import read_file_safe

def generate_pipeline_for_project(path: str, platform: str = "gitlab"):
    stack = detect_stack_by_files(path)
    package_json = read_file_safe(os.path.join(path, "package.json"))
    readme = read_file_safe(os.path.join(path, "README.md"))

    prompt = f"""
You are an expert DevOps engineer. Generate a {platform} CI/CD pipeline file for a project.
Project stack: {stack}
package.json: {package_json[:4000]}
README: {readme[:1000]}
Requirements:
- Include build, test, and deploy stages (deploy is a placeholder)
- If Node.js, include npm install, npm run build, npm test
- If Python, include venv setup, pip install, pytest
- If Java, include maven build
- Return only the pipeline script text
- Do not include extra explanation or markdown fences
"""

    pipeline_text = get_completion(prompt).strip()

    # Escape line breaks and quotes for safe JSON
    pipeline_text_safe = json.dumps(pipeline_text)[1:-1]  # remove outer quotes

    if platform.lower() == "gitlab":
        filename = ".gitlab-ci.yml"
    elif platform.lower() == "github":
        filename = ".github/workflows/ci-cd.yml"
    elif platform.lower() == "jenkins":
        filename = "Jenkinsfile"
    else:
        filename = "pipeline.txt"

    return {
        "filename": filename,
        "content": pipeline_text_safe
    }
