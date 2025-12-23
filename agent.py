import requests
import subprocess
import json
import os
import shutil
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
PROJECTS_DIR = "projects"
GITHUB_DIR = os.path.join(PROJECTS_DIR, "github")


def ask_llm(user_input):
    prompt = f"""
You are an AI deployment agent.

User command: "{user_input}"

If the user provides a GitHub URL, respond:
{{"action": "deploy_github", "repo_url": "<github_url>"}}

If the user wants to deploy a local project, respond:
{{"action": "deploy_local", "project": "website-1"}}

Respond ONLY in JSON.
"""

    response = requests.post(
        OLLAMA_URL,
        json={"model": "llama3", "prompt": prompt, "stream": False}
    )

    raw = response.json().get("response", "").strip()

    print("🧠 LLM raw output:")
    print(raw)

    start = raw.find("{")
    end = raw.rfind("}") + 1

    return json.loads(raw[start:end])


def run_cmd(cmd, cwd=None):
    subprocess.run(cmd, shell=True, cwd=cwd)


def deploy_local(project):
    project_path = os.path.join(PROJECTS_DIR, project)

    if not os.path.isdir(project_path):
        print("❌ Local project not found:", project)
        return

    print(f"🤖 Deploying local project: {project}")
    run_cmd("vercel --prod --yes", cwd=project_path)
    print("✅ Deployment completed")


def deploy_github(repo_url):
    repo_name = repo_url.rstrip("/").split("/")[-1].replace(".git", "")
    repo_path = os.path.join(GITHUB_DIR, repo_name)

    if os.path.exists(repo_path):
        shutil.rmtree(repo_path)

    print(f"📥 Cloning {repo_url}")
    run_cmd(f"git clone {repo_url}", cwd=GITHUB_DIR)

    site_root = None
    for root, dirs, files in os.walk(repo_path):
        if "index.html" in files:
            site_root = root
            break

    if not site_root:
        print("❌ index.html not found anywhere in repo.")
        return

    print(f"📁 Found static site at: {site_root}")
    print("🚀 Deploying GitHub project...")

    result = subprocess.run(
        "vercel --prod --yes",
        shell=True,
        cwd=site_root,
        capture_output=True,
        text=True
    )

    print(result.stdout)

    match = re.search(r"https://[^\s]+vercel\.app", result.stdout)
    if match:
        print(f"🌍 LIVE_URL: {match.group(0)}")

    print("✅ GitHub project deployed")


def agent():
    user_input = input("🗣️  You: ")
    task = ask_llm(user_input)

    if task["action"] == "deploy_local":
        deploy_local(task["project"])

    elif task["action"] == "deploy_github":
        deploy_github(task["repo_url"])

    else:
        print("❌ Unknown action")


if __name__ == "__main__":
    agent()

