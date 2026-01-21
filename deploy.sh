#!/bin/bash

# Deploy web
echo "Deploying web (port 60001)..."
cd web
docker compose up -d --build
cd ..

# Deploy web2
echo "Deploying web2 (port 60002)..."
cd web2
docker compose up -d --build
cd ..

# Deploy web3
echo "Deploying web3 (port 60003)..."
cd web3
docker compose up -d --build
cd ..

echo "All challenges deployed!"
