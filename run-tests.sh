#!/bin/bash
# Test Script for Event Ledger Project

set -e

echo "=========================================="
echo "Running Event Ledger Tests"
echo "=========================================="
echo ""

# Run all tests
echo "Running all tests..."
mvn test

# Gateway tests
echo ""
echo "Running Gateway tests..."
mvn test -pl gateway

# Account Service tests
echo ""
echo "Running Account Service tests..."
mvn test -pl account-service

# Specific test classes
echo ""
echo "Running integration tests..."
mvn test -Dtest=EventServiceIntegrationTest
mvn test -Dtest=AccountServiceIntegrationTest

echo ""
echo "=========================================="
echo "All tests completed!"
echo "=========================================="
