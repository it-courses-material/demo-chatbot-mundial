#!/usr/bin/env python3
"""
Servidor FastAPI con AG-UI adapter para el agente ADK.
Expone el agente deployado en Vertex AI Agent Engine via protocolo AG-UI.
"""

import os
import sys

# Add app directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from app.agent import root_agent
from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint

# Wrap ADK agent with AG-UI adapter
adk_agent = ADKAgent(
    adk_agent=root_agent,
    user_id="demo_user",
    session_timeout_seconds=3600,
    use_in_memory_services=True,
)

# Create FastAPI app
fastapi_app = FastAPI(title="Chatbot Mundial - AG-UI Server")

# Add AG-UI endpoint
add_adk_fastapi_endpoint(fastapi_app, adk_agent, path="/agent")

@fastapi_app.get("/")
async def root():
    return {"message": "Chatbot Mundial AG-UI Server", "agent_path": "/agent"}

@fastapi_app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    print("Starting AG-UI server on http://localhost:8000")
    print("Agent endpoint: http://localhost:8000/agent")
    uvicorn.run(fastapi_app, host="0.0.0.0", port=8000)
