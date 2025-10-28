#!/bin/bash
# Master script to set up and run the entire blockchain AML system

echo "🚀 Setting up blockchain AML system..."

# Check if virtual environment exists, create if needed
if [ ! -d ".venv" ]; then
    echo "📦 Creating Python virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "🐍 Activating Python environment..."
source .venv/bin/activate

# Install dependencies
echo "📚 Installing Python dependencies..."
pip install -r requirements.txt

# Build smart contracts
echo "🔨 Building smart contracts..."
forge build

# Run tests
echo "🧪 Running smart contract tests..."
forge test

# Run ML components
echo "🧠 Running ML components..."
cd ml
python ensemble.py
python mixer_detection.py
python robust_aggregation.py

# Optional - only run if SHAP is installed
if python -c "import shap" &> /dev/null; then
    python explainability.py
fi

# Optional - only run if Neo4j credentials are available
if [ -f "neo4j_credentials.txt" ]; then
    python knowledge_graph.py
fi

cd ..

# Deploy contracts (only if anvil is running)
echo "🌐 Checking if local Ethereum node is running..."
if nc -z localhost 8545 2>/dev/null; then
    echo "🚀 Deploying contracts..."
    forge script script/Deploy.s.sol --rpc-url http://localhost:8545 --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80 --broadcast
else
    echo "⚠️ Local Ethereum node not detected. Skipping deployment."
    echo "To deploy contracts, run 'anvil' in a separate terminal and run this script again."
fi

echo "✅ Setup complete!"
echo "Next steps:"
echo "1. Start a local Ethereum node with 'anvil' (if not already running)"
echo "2. Deploy contracts with 'forge script script/Deploy.s.sol --rpc-url http://localhost:8545 --private-key YOUR_KEY --broadcast'"
echo "3. Update contract addresses in oracle/oracle.ts"
echo "4. Run the oracle with 'cd oracle && ts-node oracle.ts'"