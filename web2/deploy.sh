#!/bin/bash

echo "================================================"
echo "  King Webtech CTF Challenge - Docker Deploy"
echo "================================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if docker-compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ docker-compose is not installed. Please install docker-compose first."
    exit 1
fi

echo "✅ Docker and docker-compose are installed"
echo ""

# Create data directory for database persistence
mkdir -p data
echo "✅ Created data directory for database persistence"
echo ""

# Build and start the container
echo "🔨 Building Docker image..."
docker-compose build

echo ""
echo "🚀 Starting container..."
docker-compose up -d

echo ""
echo "⏳ Waiting for container to be healthy..."
sleep 5

# Check if container is running
if docker ps | grep -q kingwebtech_ctf; then
    echo ""
    echo "================================================"
    echo "✅ King Webtech CTF Challenge is now running!"
    echo "================================================"
    echo ""
    echo "🌐 Access the challenge at: http://localhost:5000"
    echo ""
    echo "📝 Admin Credentials:"
    echo "   Username: admin"
    echo "   Password: FaUzAANJuara1LKS"
    echo ""
    echo "🚩 Flag: THPCTF{5eJAraH_k!n6MeLAWAn_30oR4N9}"
    echo ""
    echo "📊 View logs: docker-compose logs -f"
    echo "🛑 Stop challenge: docker-compose down"
    echo "================================================"
else
    echo ""
    echo "❌ Failed to start container. Check logs with: docker-compose logs"
    exit 1
fi
