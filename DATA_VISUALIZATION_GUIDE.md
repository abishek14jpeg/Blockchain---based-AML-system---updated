# 🎨 Complete Data Visualization & Analysis Guide

## 📊 Three-Part Visualization System

The Blockchain AML System now includes three comprehensive visualization platforms:

---

## 1️⃣ **Data Analysis & Visualization Page** (NEW! ⭐)

**URL**: `http://localhost:5000/data-analysis`

### Features

#### 📝 Input Transaction Data Entry
- Enter all 10 transaction features
- Quick-load example transactions (Normal & Suspicious)
- Real-time form validation

#### 📊 Interactive Visualizations
- **Radar Chart**: All features in one multi-dimensional view
- **Feature Distribution**: Bar chart showing relative feature values
- **Temporal Pattern**: Hour-of-day transaction timing visualization
- **Risk Factor Analysis**: Individual risk contribution for each factor
- **Scatter Plot**: Amount vs Frequency relationship
- **Feature Importance**: Shows which features matter most for predictions

#### 📈 Input Data Summary
- Transaction amount
- 24-hour frequency
- Unique counterparties count
- Account age
- **Risk Level Indicator** (Low/Medium/High with score)

#### 🔄 Comparison Analysis
- Your input vs Normal transaction range
- Your input vs Suspicious transaction range
- Status indicator (✓ Normal or ⚠️ Suspicious)

#### 🎯 Prediction Integration
- Make real-time predictions
- Confidence scores
- Timestamp tracking

---

## 2️⃣ **ML Model Visualizations Page** (Existing)

**URL**: `http://localhost:5000/visualizations`

### Features

#### 📊 Model Metrics Overview
- Random Forest Accuracy: 99.1%
- Isolation Forest Accuracy: 86.5%
- AUC Scores
- Test samples count

#### 🔲 Confusion Matrices (Both Models)
- Random Forest CM
- Isolation Forest CM
- Classification metrics (Precision, Recall, F1-Score)

#### 📈 ROC Curve Analysis
- True Positive vs False Positive Rate
- Area Under Curve (AUC)
- Model performance visualization

#### ⭐ Feature Importance
- Top 10 most important features
- Percentage contribution bars
- Visual ranking

#### 🔄 Model Comparison
- Side-by-side accuracy comparison
- Performance metrics visualization

---

## 3️⃣ **Live Prediction Dashboard** (Existing)

**URL**: `http://localhost:5000`

### Features
- **Live Prediction Interface** with real-time form
- Transaction input fields
- Instant ML predictions
- System health status
- Service connectivity checks

---

## 📊 Understanding the Visualizations

### Data Analysis Page Visualizations

#### **Radar Chart**
- Shows all 6 main features in a radar format
- Your data (blue) vs normal patterns
- Easy to spot anomalies (outliers)

```
What to look for:
- Bulges in the radar = High values in those features
- Symmetric = Balanced transaction
- Asymmetric = Some features stand out
```

#### **Risk Factor Analysis**
- Breakdown of which factors contribute to risk
- Color-coded (Green=Low, Orange=Medium, Red=High)
- Visual risk distribution

```
Red factors indicate:
- High transaction frequency
- Many unique counterparties
- Very new account
- Large amount
- Unusual time of day
- High gas fees
```

#### **Temporal Pattern Chart**
- Shows which hour of day your transaction occurs
- Highlights unusual times (0-6 AM, 10+ PM)
- AML indicator: Normal hours = 6 AM - 10 PM

```
Red = 3 AM (very suspicious)
Green = 2 PM (normal business hour)
```

#### **Comparison Table**
- Side-by-side with normal & suspicious ranges
- Quick reference for each feature
- Status icon (✓ or ⚠️)

---

## 🔍 Feature Analysis in Visualizations

### **unique_counterparties**
Visualization shows:
- Your value vs Normal (1-5)
- Your value vs Suspicious (20+)
- Risk contribution %

```
Visual indicator:
1-5 = ✓ Normal (green)
6-20 = ⚠️ Medium (orange)
20+ = 🚨 High (red)
```

### **frequency_24h**
Visualization shows:
- Transaction count in last 24h
- Normal pattern: 2-5 per day
- Suspicious pattern: 50+ per day

```
Visual indicator:
2-5 = ✓ Normal
10-30 = ⚠️ Medium
50+ = 🚨 High
```

### **account_age_days**
Visualization shows:
- Age relative to account creation
- New accounts = Higher risk
- Established accounts = Lower risk

```
Risk increases as age decreases:
365+ days = ✓ Low risk
30-180 days = ⚠️ Medium risk
0-30 days = 🚨 High risk
```

---

## 📋 API Endpoints for Data

### Get Confusion Matrix Data
```bash
curl http://localhost:8000/visualizations/confusion-matrix-data
```

### Get All Model Metrics
```bash
curl http://localhost:8000/visualizations/all-metrics
```

### Get Feature Importance
```bash
curl http://localhost:8000/visualizations/feature-importance
```

### Make a Prediction (with Visualization)
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 10000,
    "frequency_24h": 5,
    "unique_counterparties": 2,
    "hour_of_day": 14,
    "gas_price": 50,
    "is_contract": 0,
    "account_age_days": 365,
    "balance": 50000,
    "token_type_numeric": 0,
    "high_gas_fee": 0
  }'
```

---

## 🎯 Use Cases for Each Visualization

### Use Data Analysis Page When...
- ✅ You want to understand specific transactions
- ✅ You're investigating a particular wallet
- ✅ You want to see patterns visually
- ✅ You need to compare transactions side-by-side
- ✅ You want to experiment with "what-if" scenarios

### Use ML Visualizations Page When...
- ✅ You want to evaluate model performance
- ✅ You're assessing accuracy and reliability
- ✅ You need to see confusion matrices
- ✅ You want ROC curve analysis
- ✅ You're reviewing feature importance

### Use Live Prediction When...
- ✅ You need quick predictions
- ✅ You want system status
- ✅ You're testing connectivity
- ✅ You need real-time analysis

---

## 🚀 Quick Navigation

### From Dashboard
Click navigation links at top of page:
- **Dashboard** - Main page
- **Data Analysis** - Transaction analysis & visualization
- **ML Visualizations** - Model performance metrics

### Direct URLs
```
http://localhost:5000              Dashboard
http://localhost:5000/data-analysis    Data Analysis & Visualization
http://localhost:5000/visualizations   ML Model Visualizations
```

---

## 📊 Example: Analyzing a Suspicious Transaction

### Step 1: Go to Data Analysis
```
http://localhost:5000/data-analysis
```

### Step 2: Load Example
```
Click "Example: Suspicious Tx" button
```

### Step 3: View Visualizations
You'll see:
- ⚠️ Risk Level: HIGH (85/100)
- 📈 Radar chart shows spikes in:
  - Frequency (50 transactions)
  - Counterparties (25 unique)
  - Late hour timing (3 AM)
  - New account (5 days)
- 🔴 Risk factors highlighted in RED

### Step 4: Make Prediction
```
Click "Make Prediction" button
Result: Illicit ⚠️ (Confidence: 96%)
```

---

## 🔄 Comparing Transactions

### Normal Transaction Visualization
```
✓ Amount: $1,000
✓ Frequency: 2/day
✓ Counterparties: 1
✓ Account age: 365 days
✓ Time: 2 PM
✓ Risk: LOW (15/100)
```

### Suspicious Transaction Visualization
```
🚨 Amount: $150,000
🚨 Frequency: 50/day
🚨 Counterparties: 25
🚨 Account age: 5 days
🚨 Time: 3 AM
🚨 Risk: HIGH (85/100)
```

---

## 📈 Exporting & Reporting

### Screenshots
- Take screenshots of any visualization
- Export data comparison tables
- Share risk analysis charts

### API Data
- Export raw confusion matrix data
- Get feature importance scores
- Access model metrics JSON

---

## 💡 Best Practices

1. **Always Check Multiple Visualizations**
   - Data analysis for specifics
   - ML visualizations for model health
   - Predictions for final decision

2. **Use Comparisons**
   - Compare against normal ranges
   - Compare against suspicious ranges
   - Identify deviations

3. **Consider Context**
   - One high value ≠ illicit
   - Multiple factors together = stronger signal
   - Use risk score as guide, not absolute

4. **Monitor Trends**
   - Track changes over time
   - Watch for pattern shifts
   - Update understanding of risk

---

## 🆘 Troubleshooting Visualizations

### Charts Not Loading
```bash
# Check ML service is running
curl http://localhost:8000/health

# Check network connectivity
curl http://localhost:8000/visualizations/all-metrics
```

### Data Not Updating
```bash
# Refresh page
Ctrl+R or Cmd+R

# Clear cache
Ctrl+Shift+Delete
```

### Predictions Not Working
```bash
# Verify all fields have values
# Check no fields are empty
# Try example buttons first
```

---

## 📚 Summary

**Three visualization systems working together:**

| Page | URL | Purpose |
|------|-----|---------|
| Dashboard | `/` | Main hub & system status |
| Data Analysis | `/data-analysis` | Analyze & visualize input data |
| ML Visualizations | `/visualizations` | Model performance & metrics |

**All accessible from top navigation menu** ✨

---

**Ready to visualize AML data! 📊 Happy analyzing!**
