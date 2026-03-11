# Privacy Compliance Knowledge Graph

A lightweight API that models privacy obligations as graph relationships and lets users query controls associated with a regulation or principle.

## Why it matters
This shows how privacy requirements can become structured, machine-readable knowledge that supports compliance tooling, playbooks, and AI assistants.

## Features
- In-memory graph of regulations, principles, and controls
- Query paths from regulation to control requirements
- Simple API endpoints for exploration

## Stack
- Python 3.11
- FastAPI
- NetworkX

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8003
```
