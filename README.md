# Chatbot Mundial - CopilotKit + Google ADK

Agente de chat sobre la Copa del Mundo, integrado con CopilotKit y deployable en Vertex AI Agent Engine.

## Arquitectura

### Modo Local (Desarrollo)
```
Frontend (:3000) → CopilotKit → AG-UI Server (:8000) → ADK Agent (local)
```

### Modo Remoto (Producción)
```
Frontend (:3000) → CopilotKit → AG-UI Server (:8000) → Vertex AI Agent Engine
```

---

## Quick Start

```bash
# 1. Clonar el repo
git clone <repo-url>
cd chatbot-mundial

# 2. Crear y activar entorno virtual
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# o: .venv\Scripts\activate  # Windows

# 3. Configurar variables de entorno
cp .env.example .env
# Editar .env con tus valores reales

# 4. Instalar dependencias Python
pip install -e ".[ag-ui]"

# 5. Instalar dependencias Node.js
cd web/my-app && npm install && cd ../..

# 6. Autenticarse con Google Cloud
gcloud auth application-default login

# 7. Iniciar todo (ver sección "Ejecución" abajo)
```

---

## Paso 1: Instalación

### 1.1 Requisitos previos

- **Python**: 3.12+
- **Node.js**: 18+
- **Google Cloud SDK**: `gcloud` instalado
- **Git**: Para clonar el repositorio

### 1.2 Clonar el repositorio

```bash
git clone <tu-repo-url>
cd chatbot-mundial
```

### 1.3 Crear entorno virtual (recomendado)

**Opción A: Usando venv (incluido en Python)**

```bash
# Crear entorno virtual
python -m venv .venv

# Activar entorno virtual
# En macOS/Linux:
source .venv/bin/activate
# En Windows:
.venv\Scripts\activate

# Verificar que está activado (debe mostrar la ruta al venv)
which python
# Output: /ruta/al/proyecto/.venv/bin/python
```

**Opción B: Usando UV (más rápido)**

```bash
# Crear y activar entorno virtual con UV
uv venv .venv
source .venv/bin/activate  # macOS/Linux
# o: .venv\Scripts\activate  # Windows
```

**Desactivar el entorno virtual:**
```bash
deactivate
```

### 1.4 Instalar dependencias Python

Con el entorno virtual **activado**:

```bash
# Opción A: Con pip
pip install -e ".[ag-ui]"

# Opción B: Con UV (más rápido)
uv pip install -e ".[ag-ui]"
```

### 1.5 Instalar dependencias Node.js

```bash
cd web/my-app
npm install
cd ../..
```

### 1.6 Autenticación con Google Cloud

```bash
# Login con gcloud
gcloud auth login

# Configurar credenciales de aplicación (necesario para ADK)
gcloud auth application-default login

# Verificar proyecto activo
gcloud config get-value project
```

---

## Paso 2: Ejecución en Modo Local

Usa el agente ADK local (no requiere deployment en GCP).

### Terminal 1 — AG-UI Server

```bash
python ag_ui_server.py
```

Verificás que esté funcionando:
```bash
curl http://localhost:8000/health
# {"status": "ok", "mode": "local", "remote_agent": null}
```

### Terminal 2 — Next.js Frontend

```bash
cd web/my-app
npm run dev
```

### Verificar funcionamiento

1. Abrir http://localhost:3000
2. Hacer clic en el botón del chat (esquina inferior derecha)
3. Escribir: "¿Quién ganó el Mundial 2022?"

---

## Paso 3: Deployment a GCP

Deploya el agente en Vertex AI Agent Engine para usarlo en modo remoto.

### 3.1 Verificar requisitos

```bash
# Verificar gcloud
gcloud --version

# Verificar agents-cli
agents-cli --version
# Si no está instalado: pip install google-agents-cli

# Verificar proyecto configurado
gcloud config get-value project
# Si no está configurado: gcloud config set project TU_PROJECT_ID
```

### 3.2 Deployar el agente

**Opción A: Usando el script**

```bash
./deploy.sh
```

**Opción B: Manual con agents-cli**

```bash
agents-cli deploy \
    --project=$(gcloud config get-value project) \
    --region=$GOOGLE_CLOUD_LOCATION
```

### 3.3 Verificar el deployment

```bash
# Listar deployments
agents-cli list deployments

# Ver logs
agents-cli logs --deployment-id=TU_DEPLOYMENT_ID
```

### 3.4 Obtener el ID del agente remoto

Después del deployment, se crea/actualiza `deployment_metadata.json`:

```bash
cat deployment_metadata.json
```

Output:

```json
{
  "remote_agent_runtime_id": "projects/TU_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID",
  "deployment_target": "agent_runtime",
  "deployment_timestamp": "2024-01-15T10:30:00"
}
```

**Copiar el valor de `remote_agent_runtime_id`** para el paso siguiente.

---

## Paso 4: Ejecución en Modo Remoto

Conecta el frontend al agente deployado en GCP.

### Opción A: Via AG-UI Server (recomendado)

El AG-UI Server actúa como proxy al agente remoto.

```bash
# Usar el ID del deployment_metadata.json
python ag_ui_server.py --remote
```

O con variable de entorno (copiá el valor desde `deployment_metadata.json` a tu `.env`):

```bash
# .env
REMOTE_AGENT_ID=projects/TU_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID
```

```bash
python ag_ui_server.py --remote
```

Verificás que esté en modo remoto:

```bash
curl http://localhost:8000/health
# {"status": "ok", "mode": "remote", "remote_agent": "projects/..."}
```

### Opción B: Conexión directa (sin AG-UI Server)

Editar `web/my-app/src/app/api/copilotkit/[[...slug]]/route.ts`:

```typescript
const runtime = new CopilotRuntime({
  agents: {
    chatbot_mundial: new HttpAgent({ 
      url: `https://${process.env.GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com/v1/${process.env.REMOTE_AGENT_ID}:run`
    }),
  },
});
```

> **Nota**: Esta opción requiere manejar autenticación en el frontend.

### Iniciar el frontend

```bash
cd web/my-app
npm run dev
```

---

## Archivos del proyecto

### Código fuente
| Archivo | Descripción |
|---------|-------------|
| `app/agent.py` | Definición del agente ADK (LlmAgent) |
| `app/agent_runtime_app.py` | Wrapper para Vertex AI Agent Engine |
| `app/app_utils/telemetry.py` | Configuración de telemetría |
| `ag_ui_server.py` | Servidor FastAPI con adapter AG-UI (local/remoto) |

### Frontend
| Archivo | Descripción |
|---------|-------------|
| `web/my-app/src/app/api/copilotkit/[[...slug]]/route.ts` | Runtime CopilotKit + HttpAgent |
| `web/my-app/src/app/layout.tsx` | Provider CopilotKit |
| `web/my-app/src/app/page.tsx` | Página con widget CopilotPopup |

### Configuración
| Archivo | Descripción |
|---------|-------------|
| `pyproject.toml` | Dependencias Python + config agents-cli |
| `web/my-app/package.json` | Dependencias Node.js |
| `deployment_metadata.json` | ID del agente remoto (auto-generado, no commitear) |
| `.env` | Variables de entorno locales (no commitear) |
| `.env.example` | Plantilla de variables de entorno |
| `deploy.sh` | Script de deployment automatizado |

---

## Troubleshooting

### Puerto 8000 en uso

```bash
lsof -ti:8000 | xargs kill -9
```

### Error de autenticación con Google

```bash
gcloud auth application-default login
```

### agents-cli no encontrado

```bash
pip install google-agents-cli
```

### Error "ModuleNotFoundError: No module named 'google.adk'"

```bash
pip install -e ".[ag-ui]"
```

---

## Versiones

| Paquete | Versión |
|---------|---------|
| `@copilotkit/react-core` | 1.51.3 |
| `@copilotkit/react-ui` | 1.51.3 |
| `@copilotkit/runtime` | 1.51.3 |
| `@ag-ui/client` | 0.0.42 |
| `google-adk` | >= 1.15.0 |
| `ag-ui-adk` | >= 0.1.0 |
| `next` | 16.2.9 |

---

## Comandos útiles

```bash
# Ver logs del AG-UI server
tail -f /tmp/agui.log

# Ver logs de Next.js
tail -f /tmp/next.log

# Detener todos los servicios
lsof -ti:8000 | xargs kill -9 2>/dev/null
lsof -ti:3000 | xargs kill -9 2>/dev/null

# Reinstalar dependencias limpio
rm -rf node_modules package-lock.json && npm install
```
