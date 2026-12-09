#!/bin/bash

DEPLOYMENT_NAME="deployment_yaml"
SERVICE_NAME="service_yaml"

# Verifica se a minikube está instalada e rodando
if command -v minikube > /dev/null 2>&1; then
    echo "Verifique se o Minikube está instalado e rodando..."
    if ! minikube status | grep -q "Running"; then
        echo "Minikube não está rodando. Iniciando Minikube."
        minikube start
    fi
else
    echo "Minikube não está instalado, certifique-se de ter um cluster Kubernetes local ativo."
fi

echo "Aplicando o deployment..."
kubectl apply -f $DEPLOYMENT

echo "Aplicando o service..."
kubectl apply -f $SERVICE

echo "Aguarde os pods iniciando..."
kubectl wait --for=condition=available --timeout=60s deployment/livros-api

echo "Iniciando o port-forwarding para localhost:8000 -> service porta 80..."

#rodar o port-forwarding em background
kubectl port-forward svc/livros-api-service 8000:80 >/dev/null 2>&1 &

#Da um tempo para o port-forwarding iniciar
sleep 3

#Detecar sistema operacional para aabrir o navegador
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    xdg-open http://localhost:8000
elif [[ "$OSTYPE" == "darwin"* ]]; then
    open http://localhost:8000
elif [[ "$OSTYPE" == "cygwin" ]] || [[ "$OSTYPE" == "msys" ]]; then
    start http://localhost:8000
else
    echo "Abra seu navegador em: http://localhost:8000"
fi

echo "Aplicação está rodando em http://localhost:8000"
echo "Pressione Ctrl+C para parar o port-forwarding quando desejar."
# Mantendo o script rodando para não maatar o port-forwarding
wait