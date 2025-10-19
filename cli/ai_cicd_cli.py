import argparse
import requests
import json
import os

API_BASE = os.getenv("AI_CICD_API", "http://127.0.0.1:8000")

def analyze(path):
    url = f"{API_BASE}/analyze/"
    resp = requests.post(url, json={"path": path})
    print(json.dumps(resp.json(), indent=2))

def generate(path, platform):
    url = f"{API_BASE}/generate/"
    resp = requests.post(url, json={"path": path, "platform": platform})
    data = resp.json()
    pipeline = data.get("pipeline")
    if pipeline:
        # write file depending on platform
        if platform == "gitlab":
            fname = os.path.join(path, ".gitlab-ci.yml")
        elif platform == "github":
            wf_dir = os.path.join(path, ".github", "workflows")
            os.makedirs(wf_dir, exist_ok=True)
            fname = os.path.join(wf_dir, "ci.yml")
        else:
            fname = os.path.join(path, "Jenkinsfile")
        with open(fname, "w", encoding="utf-8") as f:
            f.write(pipeline)
        print(f"Pipeline written to {fname}")
    else:
        print("No pipeline returned. Response:", data)

def debug(log_file, context=None):
    url = f"{API_BASE}/debug/"
    logs = open(log_file, "r", encoding="utf-8").read()
    resp = requests.post(url, json={"logs": logs, "context": context})
    print(json.dumps(resp.json(), indent=2))

def main():
    parser = argparse.ArgumentParser("ai-cicd")
    sub = parser.add_subparsers(dest="cmd")
    a = sub.add_parser("analyze")
    a.add_argument("path")
    g = sub.add_parser("generate")
    g.add_argument("path")
    g.add_argument("--platform", default="gitlab")
    d = sub.add_parser("debug")
    d.add_argument("logfile")
    args = parser.parse_args()
    if args.cmd == "analyze":
        analyze(args.path)
    elif args.cmd == "generate":
        generate(args.path, args.platform)
    elif args.cmd == "debug":
        debug(args.logfile)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
