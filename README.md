# Agentic AI Deployer

## Overview
This project implements an **Agentic AI-based automated deployment system** that allows users to deploy static websites using natural language commands.

The system uses a **local Large Language Model (LLaMA 3 via Ollama)** to interpret user intent and autonomously deploy projects to the cloud.

---

## Features
- Natural language deployment commands
- Local project deployment
- GitHub repository deployment
- Local LLM (Ollama + LLaMA 3)
- Fully automated Vercel deployment
- Web-based interface
- Extensible agent architecture

---

## Tech Stack
- Python
- Flask
- Ollama
- LLaMA 3
- Vercel CLI
- HTML/CSS/JavaScript

---

## Project Structure
agentic-ai-deployer/
├── agent.py
├── server.py
├── ui/
├── projects/

---

## How It Works
1. User enters a deployment command via web interface
2. Backend forwards command to AI agent
3. LLM extracts intent
4. Agent performs deployment autonomously
5. Live deployment URL is returned

---

## Future Enhancements
- Security scanning agent
- Vulnerability detection
- Backend service deployment
- CI/CD pipeline integration
- Authentication and access control
- Multi-cloud support

---

## Author
Syed Muzzammil
Final Year Project – BE CSE

