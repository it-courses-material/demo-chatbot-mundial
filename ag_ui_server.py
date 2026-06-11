#!/usr/bin/env python3
"""
Servidor FastAPI con AG-UI adapter para el agente ADK.
Soporta dos modos:
  1. Modo LOCAL: Usa el agente ADK local (app/agent.py)
  2. Modo REMOTO: Proxy al agente deployado en Vertex AI Agent Engine

Uso:
  python ag_ui_server.py              # Modo local (default)
  python ag_ui_server.py --remote     # Modo remoto (usa REMOTE_AGENT_ID o deployment_metadata.json)
"""

import argparse
import json
import os
import sys

# Add app directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
import httpx

# Parse arguments
parser = argparse.ArgumentParser(description="AG-UI Server for Chatbot Mundial")
parser.add_argument("--remote", action="store_true", help="Usar agente remoto en GCP")
parser.add_argument("--agent-id", type=str, help="ID del agente remoto (opcional)")
args = parser.parse_args()

# Determine agent mode
USE_REMOTE = args.remote or os.environ.get("USE_REMOTE_AGENT", "false").lower() == "true"
REMOTE_AGENT_ID = args.agent_id or os.environ.get("REMOTE_AGENT_ID")

# Load from deployment_metadata.json if not provided
if USE_REMOTE and not REMOTE_AGENT_ID:
    try:
        with open("deployment_metadata.json", "r") as f:
            metadata = json.load(f)
            REMOTE_AGENT_ID = metadata.get("remote_agent_runtime_id")
            print(f"Loaded agent ID from deployment_metadata.json: {REMOTE_AGENT_ID}")
    except FileNotFoundError:
        print("Warning: deployment_metadata.json not found and REMOTE_AGENT_ID not set")

# Create FastAPI app
fastapi_app = FastAPI(title="Chatbot Mundial - AG-UI Server")

if USE_REMOTE and REMOTE_AGENT_ID:
    # ===== MODO REMOTO: Proxy al agente en Vertex AI =====
    print(f"Starting in REMOTE mode")
    print(f"Proxy to: {REMOTE_AGENT_ID}")
    
    @fastapi_app.post("/agent")
    async def agent_proxy(request: dict):
        """Proxy requests to remote Vertex AI Agent Engine."""
        try:
            # Import here to avoid loading if not needed
            from google.auth import default as google_auth_default
            from google.auth.transport.requests import Request
            
            # Get credentials
            credentials, project = google_auth_default()
            credentials.refresh(Request())
            
            # Build the Vertex AI endpoint URL
            # Format: projects/PROJECT_ID/locations/LOCATION/reasoningEngines/ENGINE_ID
            base_url = f"https://us-east1-aiplatform.googleapis.com/v1/{REMOTE_AGENT_ID}:run"
            
            # Forward request to Vertex AI
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    base_url,
                    json=request,
                    headers={
                        "Authorization": f"Bearer {credentials.token}",
                        "Content-Type": "application/json",
                    },
                    timeout=60.0,
                )
                return response.json()
                
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Proxy error: {str(e)}")
    
    @fastapi_app.get("/")
    async def root():
        return {
            "message": "Chatbot Mundial AG-UI Server (REMOTE mode)",
            "agent_path": "/agent",
            "remote_agent": REMOTE_AGENT_ID,
        }

else:
    # ===== MODO LOCAL: Usar agente ADK local =====
    print("Starting in LOCAL mode (using local ADK agent)")
    
    from app.agent import root_agent
    from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint
    
    # Wrap ADK agent with AG-UI adapter
    adk_agent = ADKAgent(
        adk_agent=root_agent,
        user_id="demo_user",
        session_timeout_seconds=3600,
        use_in_memory_services=True,
    )
    
    # Add AG-UI endpoint
    add_adk_fastapi_endpoint(fastapi_app, adk_agent, path="/agent")
    
    @fastapi_app.get("/")
    async def root():
        return {
            "message": "Chatbot Mundial AG-UI Server (LOCAL mode)",
            "agent_path": "/agent",
        }

@fastapi_app.get("/health")
async def health():
    return {
        "status": "ok",
        "mode": "remote" if USE_REMOTE else "local",
        "remote_agent": REMOTE_AGENT_ID if USE_REMOTE else None,
    }

if __name__ == "__main__":
    import uvicorn
    print("=" * 60)
    print(f"Starting AG-UI server on http://localhost:8000")
    print(f"Health check: http://localhost:8000/health")
    print(f"Agent endpoint: http://localhost:8000/agent")
    print("=" * 60)
    uvicorn.run(fastapi_app, host="0.0.0.0", port=8000)
