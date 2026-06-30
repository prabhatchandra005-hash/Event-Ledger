#!/bin/bash
# Quick Start Script for Event Ledger Project

set -e

echo "=========================================="
echo "Event Ledger Project - Quick Start"
echo "=========================================="
echo ""

# Check Java version
echo "[1/5] Checking Java installation..."
if ! command -v java &> /dev/null; then
    echo "ERROR: Java is not installed. Please install Java 17 or later."
    exit 1
fi
JAVA_VERSION=$(java -version 2>&1 | grep -oP 'version "\K.*?(?=")')
echo "✓ Java version: $JAVA_VERSION"
echo ""

# Check Maven
echo "[2/5] Checking Maven installation..."
if ! command -v mvn &> /dev/null; then
    echo "ERROR: Maven is not installed. Please install Maven 3.8 or later."
    exit 1
fi
MVN_VERSION=$(mvn -version | head -n 1)
echo "✓ $MVN_VERSION"
echo ""

# Build project
echo "[3/5] Building project with Maven..."
mvn clean install -DskipTests
echo "✓ Build complete"
echo ""

# Check Docker
echo "[4/5] Checking Docker installation..."
if command -v docker &> /dev/null; then
    echo "✓ Docker is installed"
    echo ""
    echo "[5/5] Starting services with Docker Compose..."
    docker-compose up --build
else
    echo "✓ Docker not found - starting services locally"
    echo ""
    echo "[5/5] Starting services..."
    echo ""
    echo "Starting Account Service (port 8081)..."
    cd account-service
    mvn spring-boot:run &
    ACCOUNT_PID=$!
    sleep 5
    
    echo "Starting Gateway Service (port 8080)..."
    cd ../gateway
    mvn spring-boot:run &
    GATEWAY_PID=$!
    sleep 5
    
    echo ""
    echo "=========================================="
    echo "Services started!"
    echo "=========================================="
    echo "Gateway:        http://localhost:8080"
    echo "Account Service: http://localhost:8081"
    echo ""
    echo "Press Ctrl+C to stop services"
    echo ""
    
    wait
fi
