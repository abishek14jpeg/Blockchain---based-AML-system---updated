# 🌐 Blockchain AML System - All Pages & Links

## ✅ System Status
All services are running and ready to use!

---

## 📋 Complete Page Listing

### 🔐 Authentication

| Page | URL | Purpose |
|------|-----|---------|
| Login | `http://localhost:5000/login` | User authentication |

---

### 📊 Main Application Pages

| # | Page | URL | Description |
|---|------|-----|-------------|
| 1 | Dashboard | `http://localhost:5000` | Main system overview & status |
| 2 | Data Analysis ⭐ | `http://localhost:5000/data-analysis` | Analyze input transactions with 6 interactive charts |
| 3 | ML Visualizations | `http://localhost:5000/visualizations` | View ML model performance metrics |

---

## 🔑 Login Credentials

```
Username: admin          Password: admin123
Username: user           Password: password
Username: demo           Password: demo123
Username: aml_analyst    Password: analyst2024
```

---

## 📊 Page Details

### 1️⃣ Dashboard (Main Page)
**URL:** `http://localhost:5000`

**Features:**
- System health checks
- Service status indicators
- Quick prediction interface
- Navigation to all pages
- Real-time metrics

---

### 2️⃣ Data Analysis & Visualization (NEW! ⭐)
**URL:** `http://localhost:5000/data-analysis`

**Features:**
- 📝 Input form for 10 transaction features:
  - Amount
  - Frequency (24h)
  - Unique Counterparties
  - Transaction Hour
  - Gas Price
  - Is Contract (checkbox)
  - Account Age (days)
  - Balance
  - Token Type
  - High Gas Fee (checkbox)

- 📊 6 Interactive Visualizations:
  1. **Radar Chart** - Multi-dimensional feature view
  2. **Distribution Bar Chart** - Normalized feature values
  3. **Temporal Pattern Chart** - Hour-of-day analysis
  4. **Risk Factor Analysis** - Color-coded risk breakdown
  5. **Scatter Plot** - Amount vs Frequency relationship
  6. **Feature Importance Bars** - ML model rankings

- 🎯 Additional Features:
  - Risk Level Indicator (Low/Medium/High)
  - Comparison Table (Your Data vs Normal vs Suspicious)
  - Example Transaction Loaders
  - Real-time Prediction Integration
  - Summary Cards with Key Metrics

**How to Use:**
1. Open page
2. Enter transaction data manually OR click "Example" button
3. Click "Analyze & Visualize"
4. View all 6 charts
5. Check comparison table
6. Click "Make Prediction" for ML classification

---

### 3️⃣ ML Model Visualizations
**URL:** `http://localhost:5000/visualizations`

**Features:**
- Confusion Matrices:
  - RandomForest (99.1% accuracy)
  - IsolationForest (86.5% accuracy)
- Model Metrics:
  - Accuracy Scores
  - AUC Scores
  - Classification Reports
- ROC Curves
- Feature Importance Rankings
- Model Comparison Charts

**Displayed Metrics:**
- True Negatives (TN)
- False Positives (FP)
- False Negatives (FN)
- True Positives (TP)
- Precision, Recall, F1-Score
- Feature Rankings with Percentages

---

## 🔌 API Endpoints (ML Service)

| # | Endpoint | Method | Purpose | URL |
|---|----------|--------|---------|-----|
| 1 | Health Check | GET | Check ML service status | `http://localhost:8000/health` |
| 2 | Predict | POST | Make prediction on transaction | `http://localhost:8000/predict` |
| 3 | Model Stats | GET | Get model performance stats | `http://localhost:8000/models/stats` |
| 4 | Confusion Matrix | GET | Get confusion matrix data | `http://localhost:8000/visualizations/confusion-matrix-data` |
| 5 | All Metrics | GET | Get all model metrics | `http://localhost:8000/visualizations/all-metrics` |
| 6 | Feature Importance | GET | Get feature importance | `http://localhost:8000/visualizations/feature-importance` |

---

## 🚀 Quick Access Links

**Copy & Paste URLs:**

```
Login Page:
http://localhost:5000/login

Dashboard:
http://localhost:5000

Data Analysis (NEW!):
http://localhost:5000/data-analysis

ML Visualizations:
http://localhost:5000/visualizations
```

---

## 📱 Navigation Menu

After logging in, all pages have this top navigation:

```
[Dashboard] [Data Analysis] [ML Visualizations] [User Profile] [Logout]
```

Click any button to jump to that page!

---

## 🎯 Recommended Usage Flow

### Step-by-Step Guide:

1. **Start Services**
   ```bash
   ./start_all_services.sh
   ```

2. **Open Login Page**
   ```
   http://localhost:5000/login
   ```

3. **Login with Credentials**
   ```
   Username: admin
   Password: admin123
   ```

4. **View Dashboard**
   - Automatically redirected after login
   - Check system health

5. **Test Data Analysis Page**
   ```
   http://localhost:5000/data-analysis
   ```
   - Click "Example: Normal Tx"
   - Click "Analyze & Visualize"
   - View all 6 charts
   - See risk indicators

6. **View ML Visualizations**
   ```
   http://localhost:5000/visualizations
   ```
   - Check confusion matrices
   - View model metrics
   - Check feature importance

7. **Make Predictions**
   - On Dashboard: Quick prediction form
   - On Data Analysis: Enter data & predict
   - Check confidence scores

---

## 🔧 Service Management

### Start All Services:
```bash
cd /home/abishek14/blockchain-aml-system
./start_all_services.sh
```

### Stop All Services:
```bash
./stop_all_services.sh
```

### Manual Service Startup:

**Anvil (Blockchain):**
```bash
anvil
```

**ML Service (New Terminal):**
```bash
cd /home/abishek14/blockchain-aml-system
source .venv/bin/activate
python ml_service/app.py
```

**Auth/Dashboard (New Terminal):**
```bash
cd /home/abishek14/blockchain-aml-system
source .venv/bin/activate
python auth_system/app.py
```

---

## 📝 Port Mapping

| Service | Port | URL |
|---------|------|-----|
| Dashboard/Auth | 5000 | `http://localhost:5000` |
| ML Service API | 8000 | `http://localhost:8000` |
| Blockchain (Anvil) | 8545 | `http://localhost:8545` |

---

## 🧪 Testing Examples

### Normal Transaction (in Data Analysis):
- Amount: 500
- Frequency: 2
- Counterparties: 1
- Hour: 14
- Gas Price: 50
- Age: 1000 days
- Balance: 10000

**Result:** Risk Level LOW ✅

### Suspicious Transaction (in Data Analysis):
- Amount: 50000
- Frequency: 100
- Counterparties: 50
- Hour: 3
- Gas Price: 1000
- Age: 1 day
- Balance: 100

**Result:** Risk Level HIGH ⚠️

---

## ✨ Summary

**3 Main Pages Available:**
1. ✅ Dashboard - System overview
2. ✅ Data Analysis - Input data visualization with 6 charts
3. ✅ ML Visualizations - Model performance metrics

**All Pages Accessible From:**
- Top navigation menu (after login)
- Direct URL access
- Navigation buttons

**Ready to Use:**
- All services running
- All pages functional
- All visualizations working
- All APIs responding

---

## 📚 Related Documentation

- `QUICKSTART.md` - Quick setup guide
- `SETUP_COMPLETE.md` - Feature overview
- `DATA_VISUALIZATION_GUIDE.md` - Detailed visualization guide
- `README.md` - Project overview
- `ALL_COMMANDS_AND_LINKS.md` - Terminal commands

---

**Last Updated:** October 28, 2025
**System Status:** ✅ ALL OPERATIONAL
