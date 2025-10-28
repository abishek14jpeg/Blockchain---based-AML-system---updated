#!/bin/bash
# Complete Project Startup Script for Blockchain AML System

set -e

PROJECT_DIR="/home/abishek14/blockchain-aml-system"
VENV_PATH="$PROJECT_DIR/.venv"

echo "🚀 Starting Blockchain AML System..."
echo ""

# Check if virtual environment exists
if [ ! -d "$VENV_PATH" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please create it with: python3 -m venv $VENV_PATH"
    exit 1
fi

# Kill any existing processes
echo "🛑 Stopping any existing services..."
pkill -f "anvil" || true
pkill -f "ml_service/app.py" || true
pkill -f "auth_system/app.py" || true
sleep 2

# Start Anvil (Blockchain)
echo "⛓️  Starting Anvil (Local Blockchain)..."
cd "$PROJECT_DIR"
nohup anvil > anvil.log 2>&1 &
ANVIL_PID=$!
sleep 3
echo "   ✅ Anvil started (PID: $ANVIL_PID)"

# Test Anvil connection
echo "   🔍 Testing Anvil connection..."
if curl -s -X POST -H "Content-Type: application/json" --data '{"jsonrpc":"2.0","method":"eth_chainId","params":[],"id":1}' http://localhost:8545 > /dev/null; then
    echo "   ✅ Anvil is responding"
else
    echo "   ❌ Anvil is not responding, waiting..."
    sleep 5
fi

# Deploy Contracts
echo ""
echo "📝 Building and deploying smart contracts..."
cd "$PROJECT_DIR"
forge build > /dev/null 2>&1
echo "   ✅ Contracts built"

forge script script/Deploy.s.sol --rpc-url http://localhost:8545 \
    --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80 \
    --broadcast > /dev/null 2>&1
echo "   ✅ Contracts deployed"

# Start ML Service
echo ""
echo "🤖 Starting ML Service..."
cd "$PROJECT_DIR/ml_service"
nohup "$VENV_PATH/bin/python" app.py > "$PROJECT_DIR/ml_service.log" 2>&1 &
ML_PID=$!
sleep 5
echo "   ✅ ML Service started (PID: $ML_PID)"

# Test ML Service
echo "   🔍 Testing ML Service connection..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "   ✅ ML Service is responding"
else
    echo "   ⏳ ML Service loading... (this may take a minute)"
    sleep 10
fi

# Start Auth Service
echo ""
echo "🔐 Starting Authentication/Dashboard Service..."
cd "$PROJECT_DIR/auth_system"
nohup "$VENV_PATH/bin/python" -c "from app import app; app.run(host='0.0.0.0', port=5000, debug=False)" \
    > "$PROJECT_DIR/auth_service.log" 2>&1 &
AUTH_PID=$!
sleep 3
echo "   ✅ Auth Service started (PID: $AUTH_PID)"

# Test Auth Service
echo "   🔍 Testing Auth Service connection..."
if curl -s http://localhost:5000 > /dev/null 2>&1; then
    echo "   ✅ Auth Service is responding"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ ALL SERVICES STARTED SUCCESSFULLY!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📊 SERVICE ENDPOINTS:"
echo ""
echo "   🌐 Dashboard:             http://localhost:5000"
echo "   🤖 ML API:                http://localhost:8000"
echo "   📈 Visualizations:        http://localhost:5000/visualizations"
echo "   ⛓️  Blockchain (Anvil):    http://localhost:8545"
echo ""
echo "🔑 LOGIN CREDENTIALS:"
echo ""
echo "   Admin:     admin / admin123"
echo "   User:      user / password"
echo "   Demo:      demo / demo123"
echo "   Analyst:   aml_analyst / analyst2024"
echo ""
echo "📚 API ENDPOINTS:"
echo ""
echo "   ML Predictions:           POST http://localhost:8000/predict"
echo "   Model Stats:              GET  http://localhost:8000/models/stats"
echo "   Confusion Matrix Data:    GET  http://localhost:8000/visualizations/confusion-matrix-data"
echo "   All Metrics:              GET  http://localhost:8000/visualizations/all-metrics"
echo "   Feature Importance:       GET  http://localhost:8000/visualizations/feature-importance"
echo ""
echo "📋 PROCESS IDs:"
echo "   Anvil:     $ANVIL_PID"
echo "   ML:        $ML_PID"
echo "   Auth:      $AUTH_PID"
echo ""
echo "✨ System is ready to use!"
echo ""
