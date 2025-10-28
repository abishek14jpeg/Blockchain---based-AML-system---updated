#!/bin/bash
# Stop all services script

echo "🛑 Stopping all services..."
echo ""

# Kill processes
echo "   Stopping Anvil..."
pkill -f "anvil" || echo "   (Anvil not running)"

echo "   Stopping ML Service..."
pkill -f "ml_service/app.py" || echo "   (ML Service not running)"

echo "   Stopping Auth Service..."
pkill -f "auth_system/app.py" || echo "   (Auth Service not running)"

sleep 2

# Verify
echo ""
echo "✅ All services stopped!"
echo ""
ps aux | grep -E "(anvil|app\.py)" | grep -v grep || echo "   No services running"
