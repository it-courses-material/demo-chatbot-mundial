#!/bin/bash
# Script para deployar el agente en Google Cloud Platform
# Requiere: gcloud CLI y agents-cli instalados

set -e

echo "🚀 Deployando Chatbot Mundial a GCP..."

# Verificar autenticación
echo "🔑 Verificando autenticación con GCP..."
gcloud auth print-access-token > /dev/null 2>&1 || {
    echo "❌ Error: No estás autenticado con gcloud. Ejecutá:"
    echo "   gcloud auth login"
    exit 1
}

# Verificar que agents-cli esté instalado
if ! command -v agents-cli &> /dev/null; then
    echo "❌ Error: agents-cli no está instalado. Instalá con:"
    echo "   pip install google-agents-cli"
    exit 1
fi

# Deploy usando agents-cli
echo "📦 Deployando agente..."
agents-cli deploy \
    --project=$(gcloud config get-value project) \
    --region=us-east1

echo "✅ Deployment completado!"
echo ""
echo "Para ver el estado:"
echo "   agents-cli list deployments"
