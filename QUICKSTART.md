# 🚀 Quick Start Guide - Blockchain AML System

## One-Command Startup

The simplest way to start the entire system:

```bash
cd /home/abishek14/blockchain-aml-system
chmod +x start_all_services.sh
./start_all_services.sh
```

This will automatically:
- ✅ Start Anvil (blockchain node)
- ✅ Deploy smart contracts
- ✅ Start ML Service (port 8000)
- ✅ Start Auth/Dashboard Service (port 5000)

---

## Step-by-Step Manual Startup

If you prefer to start services individually:

### Prerequisites

```bash
# Create virtual environment (first time only)
cd /home/abishek14/blockchain-aml-system
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies (first time only)
pip install fastapi uvicorn scikit-learn pandas numpy xgboost flask requests web3 flask-cors
```

### Step 1: Start Anvil (Blockchain)

```bash
cd /home/abishek14/blockchain-aml-system
pkill anvil  # Kill any existing instances
nohup anvil > anvil.log 2>&1 &
sleep 3  # Wait for it to start

# Test connection
curl -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_chainId","params":[],"id":1}' \
  http://localhost:8545
```

**Expected Output**: `{"jsonrpc":"2.0","id":1,"result":"0x7a69"}`

---

### Step 2: Build and Deploy Contracts

```bash
cd /home/abishek14/blockchain-aml-system

# Build contracts
forge build

# Deploy contracts
forge script script/Deploy.s.sol --rpc-url http://localhost:8545 \
  --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80 \
  --broadcast
```

**Expected Output**: You should see deployed contract addresses:
```
ManifestRegistry deployed at: 0x5FbDB2315678afecb367f032d93F642f64180aa3
IncentiveContract deployed at: 0xe7f1725E7734CE288F8367e1Bb143E90bb3F0512
AdaptiveEnsemble deployed at: 0x9fE46736679d2D9a65F0992F2272dE9f3c7fa6e0
```

---

### Step 3: Start ML Service

```bash
cd /home/abishek14/blockchain-aml-system/ml_service
/home/abishek14/blockchain-aml-system/.venv/bin/python app.py

# Or in background:
nohup /home/abishek14/blockchain-aml-system/.venv/bin/python app.py > ../ml_service.log 2>&1 &
```

**Expected Output**:
```
INFO:     Started server process
INFO:app:Model training completed!
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Test it:
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"amount": 15000, "frequency_24h": 20, "unique_counterparties": 1, "hour_of_day": 3, "gas_price": 100, "is_contract": 1, "account_age_days": 10, "balance": 500, "token_type_numeric": 1, "high_gas_fee": 1}'
```

---

### Step 4: Start Auth/Dashboard Service

```bash
cd /home/abishek14/blockchain-aml-system/auth_system
/home/abishek14/blockchain-aml-system/.venv/bin/python app.py

# Or in background:
nohup /home/abishek14/blockchain-aml-system/.venv/bin/python \
  -c "from app import app; app.run(host='0.0.0.0', port=5000, debug=False)" \
  > ../auth_service.log 2>&1 &
```

**Expected Output**:
```
Database initialized with default users
🔐 Starting Blockchain AML Authentication Server...
🌐 Dashboard will be available at: http://0.0.0.0:5000
```

---

## 🌐 Access the System

Once all services are running:

| Service | URL | Purpose |
|---------|-----|---------|
| **Dashboard** | http://localhost:5000 | Main UI with login |
| **Visualizations** | http://localhost:5000/visualizations | ML Model Metrics & Charts |
| **ML API** | http://localhost:8000 | Direct ML predictions |
| **Blockchain** | http://localhost:8545 | Anvil RPC endpoint |

---

## 🔑 Login Credentials

Use any of these to login at http://localhost:5000:

| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | Admin |
| user | password | User |
| demo | demo123 | User |
| aml_analyst | analyst2024 | Analyst |

---

## 📊 Visualization Pages

### Main Visualizations Dashboard
```
http://localhost:5000/visualizations
```

This page includes:
- ✅ **Model Metrics Overview** - Accuracy, AUC, Performance
- ✅ **Random Forest Confusion Matrix** - Classification results
- ✅ **Isolation Forest Confusion Matrix** - Anomaly detection results
- ✅ **Classification Metrics** - Precision, Recall, F1-Score
- ✅ **Feature Importance** - Top features contributing to predictions
- ✅ **ROC Curve** - Model performance visualization
- ✅ **Model Comparison** - Side-by-side accuracy comparison

### Real-time API Endpoints

#### Get Confusion Matrix Data
```bash
curl http://localhost:8000/visualizations/confusion-matrix-data
```

#### Get All Metrics
```bash
curl http://localhost:8000/visualizations/all-metrics
```

#### Get Feature Importance
```bash
curl http://localhost:8000/visualizations/feature-importance
```

#### Get Model Statistics
```bash
curl http://localhost:8000/models/stats
```

---

## 🧪 Test ML Predictions

### Test with a Normal Transaction

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 1000,
    "frequency_24h": 2,
    "unique_counterparties": 1,
    "hour_of_day": 14,
    "gas_price": 25,
    "is_contract": 0,
    "account_age_days": 365,
    "balance": 50000,
    "token_type_numeric": 0,
    "high_gas_fee": 0
  }'
```

**Expected**: `"prediction": 0` (Normal)

### Test with a Suspicious Transaction

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 150000,
    "frequency_24h": 50,
    "unique_counterparties": 25,
    "hour_of_day": 3,
    "gas_price": 150,
    "is_contract": 1,
    "account_age_days": 5,
    "balance": 100,
    "token_type_numeric": 1,
    "high_gas_fee": 1
  }'
```

**Expected**: `"prediction": 1` (Illicit)

---

## 🛑 Stop Services

### Using Script
```bash
chmod +x /home/abishek14/blockchain-aml-system/stop_all_services.sh
/home/abishek14/blockchain-aml-system/stop_all_services.sh
```

### Manual Stop
```bash
pkill anvil
pkill -f "ml_service/app.py"
pkill -f "auth_system/app.py"
```

---

## 📊 Feature Explanation

### unique_counterparties
- **Definition**: Number of unique addresses a wallet transacts with
- **Normal**: 1-10 counterparties
- **Suspicious**: 50+ counterparties (mixing/tumbling indicator)
- **AML Insight**: High values suggest attempting to obscure transaction trail

### frequency_24h
- **Definition**: Number of transactions in the last 24 hours
- **Normal**: 2-5 transactions per day
- **Suspicious**: 100+ transactions per day (automated laundering)
- **AML Insight**: Unusual frequency patterns suggest bot-like behavior

---

## 🔍 Monitoring Logs

```bash
# Watch ML Service logs
tail -f /home/abishek14/blockchain-aml-system/ml_service.log

# Watch Auth Service logs
tail -f /home/abishek14/blockchain-aml-system/auth_service.log

# Watch Anvil logs
tail -f /home/abishek14/blockchain-aml-system/anvil.log
```

---

## ⚙️ Configuration

### Change ML Service Port
Edit `/home/abishek14/blockchain-aml-system/ml_service/app.py`:
```python
# Line 515
uvicorn.run("app:app", host="0.0.0.0", port=8000)  # Change port here
```

### Change Dashboard Port
Edit `/home/abishek14/blockchain-aml-system/auth_system/app.py`:
```python
# Line 213
app.run(host='0.0.0.0', port=5000, debug=False)  # Change port here
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process using port
lsof -i :5000
lsof -i :8000
lsof -i :8545

# Kill process
kill -9 <PID>
```

### ML Service Training Takes Too Long
The system trains 2 models (RandomForest + IsolationForest) on startup with 10,000 synthetic samples. This typically takes 1-2 minutes.

### Dashboard shows "Connection Refused"
Make sure all 3 services are running:
```bash
ps aux | grep -E "(anvil|app.py)" | grep -v grep
```

Should see 3 processes running.

---

## 📈 Next Steps

1. **Access Dashboard**: Open http://localhost:5000
2. **Login**: Use credentials from table above
3. **View Visualizations**: Click link in dashboard or go to http://localhost:5000/visualizations
4. **Test Predictions**: Use the prediction form or curl commands
5. **Analyze Metrics**: Review confusion matrices and ROC curves

---

## 📞 Support

For issues:
1. Check logs: `tail -f *.log`
2. Verify services: `ps aux | grep -E "(anvil|app)"`
3. Test connectivity: `curl http://localhost:8000/health`

---

**System Ready! 🎉 Happy AML Detection!**
