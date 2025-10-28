# 🎯 Complete Project Startup - All Commands & Links

## ⚡ QUICK START (Copy-Paste Ready)

### Start Everything in One Command
```bash
cd /home/abishek14/blockchain-aml-system && chmod +x start_all_services.sh && ./start_all_services.sh
```

---

## 📍 Access Everywhere

| Name | URL | Purpose |
|------|-----|---------|
| **Dashboard** | http://localhost:5000 | Main UI - Login & Dashboard |
| **Visualizations** | http://localhost:5000/visualizations | 🆕 ML Metrics & Charts |
| **ML API** | http://localhost:8000 | Direct predictions API |
| **Blockchain** | http://localhost:8545 | Anvil RPC node |

---

## 🔑 Login Credentials
All work on http://localhost:5000:
```
Username: admin          Password: admin123
Username: user           Password: password
Username: demo           Password: demo123
Username: aml_analyst    Password: analyst2024
```

---

## 📊 Step-by-Step Manual Commands

### 1️⃣ Start Anvil (Blockchain)
```bash
cd /home/abishek14/blockchain-aml-system
pkill anvil 2>/dev/null
nohup anvil > anvil.log 2>&1 &
sleep 3
```

### 2️⃣ Deploy Smart Contracts
```bash
cd /home/abishek14/blockchain-aml-system
forge build
forge script script/Deploy.s.sol --rpc-url http://localhost:8545 \
  --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80 \
  --broadcast
```

### 3️⃣ Start ML Service
```bash
cd /home/abishek14/blockchain-aml-system/ml_service
nohup /home/abishek14/blockchain-aml-system/.venv/bin/python app.py > ../ml_service.log 2>&1 &
sleep 8
```

### 4️⃣ Start Auth/Dashboard Service
```bash
cd /home/abishek14/blockchain-aml-system/auth_system
nohup /home/abishek14/blockchain-aml-system/.venv/bin/python \
  -c "from app import app; app.run(host='0.0.0.0', port=5000, debug=False)" \
  > ../auth_service.log 2>&1 &
sleep 3
```

---

## 🧪 Test Commands

### Test ML Prediction (Normal)
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"amount": 1000, "frequency_24h": 2, "unique_counterparties": 1, "hour_of_day": 14, "gas_price": 25, "is_contract": 0, "account_age_days": 365, "balance": 50000, "token_type_numeric": 0, "high_gas_fee": 0}'
```
**Expected**: `"prediction": 0` ✅

### Test ML Prediction (Illicit)
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"amount": 150000, "frequency_24h": 50, "unique_counterparties": 25, "hour_of_day": 3, "gas_price": 150, "is_contract": 1, "account_age_days": 5, "balance": 100, "token_type_numeric": 1, "high_gas_fee": 1}'
```
**Expected**: `"prediction": 1` ⚠️

### Get Confusion Matrix Data
```bash
curl http://localhost:8000/visualizations/confusion-matrix-data | python3 -m json.tool
```

### Get All Metrics
```bash
curl http://localhost:8000/visualizations/all-metrics | python3 -m json.tool
```

### Get Feature Importance
```bash
curl http://localhost:8000/visualizations/feature-importance | python3 -m json.tool | head -20
```

---

## 📈 Visualization Dashboard Features

### Available at: http://localhost:5000/visualizations

**What you'll see**:

1. **Metrics Cards** (Top)
   - Random Forest Accuracy: 99.1%
   - Isolation Forest Accuracy: 86.5%
   - RF AUC Score: ~0.995
   - Test Samples: 2,000

2. **Random Forest Section**
   - Confusion Matrix
   - Precision, Recall, F1-Score metrics

3. **Isolation Forest Section**
   - Confusion Matrix
   - Classification metrics

4. **Feature Importance Chart**
   - Top 10 features
   - Visual importance bars

5. **ROC Curve Analysis**
   - True Positive vs False Positive Rate
   - AUC visualization

6. **Model Comparison Chart**
   - Side-by-side accuracy

---

## 🔍 Understanding the Metrics

### Confusion Matrix Explained
```
                  Predicted Normal | Predicted Illicit
Actual Normal         TN (1697)    |    FP (3)
Actual Illicit        FN (15)      |    TP (285)
```

- **TN**: Correctly identified normal (good!)
- **FP**: False alarms on normal (bad - false positives)
- **FN**: Missed illicit (bad - false negatives)
- **TP**: Caught illicit (good!)

### Key Features

**unique_counterparties**: 
- Normal: 1-10
- Red flag: 50+
- Why: Money laundering uses many addresses

**frequency_24h**:
- Normal: 2-5 txns/day
- Red flag: 100+ txns/day
- Why: Rapid transactions = bot behavior

---

## 🛑 Stop All Services

```bash
# Using script
chmod +x /home/abishek14/blockchain-aml-system/stop_all_services.sh
/home/abishek14/blockchain-aml-system/stop_all_services.sh

# Or manually
pkill anvil
pkill -f "ml_service/app.py"
pkill -f "auth_system/app.py"
```

---

## 📋 Verify Services Running

```bash
# Check all listening ports
ss -tlnp | grep -E "(5000|8000|8545)"

# Should show:
# LISTEN ... 0.0.0.0:8000  (ML Service)
# LISTEN ... 127.0.0.1:8545 (Anvil)
# LISTEN ... 0.0.0.0:5000  (Auth/Dashboard)
```

---

## 📝 View Logs

```bash
# ML Service
tail -f /home/abishek14/blockchain-aml-system/ml_service.log

# Auth Service
tail -f /home/abishek14/blockchain-aml-system/auth_service.log

# Anvil
tail -f /home/abishek14/blockchain-aml-system/anvil.log
```

---

## 🎯 What Each Service Does

### Anvil (Port 8545)
- Local blockchain node
- Used for smart contract deployment
- Provides test accounts with ETH

### ML Service (Port 8000)
- FastAPI server
- Trains models on startup (1-2 min)
- Provides `/predict` endpoint
- Serves visualization data

### Auth/Dashboard (Port 5000)
- Flask web application
- Login/Authentication
- Main dashboard UI
- Visualization page (NEW!)
- Proxies ML predictions

---

## 🆕 What's New

### ✨ Visualization Dashboard
- Complete ML model metrics
- Confusion matrices for both models
- Feature importance chart
- ROC curve analysis
- Model comparison
- Real-time data loading

### 📍 New Routes
- `/visualizations` - Main page
- `/api/visualizations/confusion-matrix-data` - Metrics
- `/api/visualizations/all-metrics` - All stats
- `/api/visualizations/feature-importance` - Feature data

### 🚀 New Scripts
- `start_all_services.sh` - Start everything
- `stop_all_services.sh` - Stop everything

---

## 🐛 Troubleshooting

### Service won't start?
```bash
# Kill all and restart
pkill -f "anvil"; pkill -f "app.py"
sleep 2
./start_all_services.sh
```

### Port already in use?
```bash
# Find process
lsof -i :5000
# Kill it
kill -9 <PID>
```

### ML Service taking long?
- First run trains models (1-2 minutes)
- Subsequent runs faster
- Check: `tail -f ml_service.log`

### Visualizations not loading?
```bash
# Check if ML service is running
curl http://localhost:8000/health

# Check if auth service running
curl http://localhost:5000
```

---

## 📚 Reference Files

```
/home/abishek14/blockchain-aml-system/
├── QUICKSTART.md ..................... Full guide with all details
├── SETUP_COMPLETE.md ................ Complete setup summary
├── start_all_services.sh ............ Auto-start script
├── stop_all_services.sh ............ Auto-stop script
├── auth_system/
│   ├── app.py ....................... Updated with visualization routes
│   └── templates/
│       └── visualizations.html ...... NEW! Visualization dashboard
├── ml_service/
│   └── app.py ....................... ML endpoints (unchanged)
└── *.log ............................ Service logs
```

---

## ✅ Checklist

Before using:
- [ ] Run startup script or manual commands
- [ ] Check `ss -tlnp` shows 3 services
- [ ] Visit http://localhost:5000 and login
- [ ] Visit http://localhost:5000/visualizations
- [ ] Test prediction with curl command
- [ ] View confusion matrix on dashboard

---

## 🎉 You're Ready!

**All services are running and configured:**
- ✅ Blockchain (Anvil)
- ✅ ML Service with visualizations
- ✅ Dashboard with authentication
- ✅ Confusion matrix visualization
- ✅ Feature importance charts
- ✅ ROC curve analysis

**Next steps:**
1. Access http://localhost:5000
2. Login with any credentials above
3. Click to visualization page
4. Analyze model performance
5. Make test predictions

---

**Happy AML Detection! 🎯**
