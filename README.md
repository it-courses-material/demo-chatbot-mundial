# Chatbot Mundial - CopilotKit + Google ADK

Agente de chat sobre la Copa del Mundo, integrado con CopilotKit y deployado en Vertex AI Agent Engine.

## Arquitectura

```
Frontend (Next.js :3000) → CopilotKit Runtime → AG-UI Server (:8000) → ADK Agent
```

## Requisitos

- Python 3.12+
- Node.js 18+
- Google Cloud authentication (`gcloud auth application-default login`)

## Instalación

### Backend (Python)

```bash
# Instalar dependencias
pip install -e .

# O con UV
uv pip install -e .
```

### Frontend (Next.js)

```bash
cd web/my-app
npm install
```

## Ejecución

### Terminal 1 — AG-UI Server

```bash
python ag_ui_server.py
```

### Terminal 2 — Frontend

```bash
cd web/my-app
npm run dev
```

Abrir http://localhost:3000

## Archivos clave

| Archivo | Descripción |
|---------|-------------|
| `app/agent.py` | Definición del agente ADK |
| `ag_ui_server.py` | Servidor FastAPI con adapter AG-UI |
| `web/my-app/src/app/api/copilotkit/[[...slug]]/route.ts` | Runtime CopilotKit |
| `web/my-app/src/app/layout.tsx` | Provider de CopilotKit |
| `web/my-app/src/app/page.tsx` | Página con widget de chat |

## Versiones

- `@copilotkit/react-core`: 1.51.3
- `@copilotkit/react-ui`: 1.51.3
- `@copilotkit/runtime`: 1.51.3
- `@ag-ui/client`: 0.0.42
- `google-adk`: >= 1.15.0
- `ag-ui-adk`: >= 0.1.0
