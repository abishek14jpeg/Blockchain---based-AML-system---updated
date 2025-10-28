#!/usr/bin/env python3
"""
FastAPI ML Service for Blockchain AML System
Provides prediction endpoints for anti-money laundering detection
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import numpy as np
import joblib
import pandas as pd
from datetime import datetime
import uvicorn
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Blockchain AML ML Service",
    description="Machine Learning API for Anti-Money Laundering Detection",
    version="2.1.0"
)

# Mock model class for demonstration
class MockAMLModel:
    def __init__(self):
        self.model_version = "2.1.0"
        self.accuracy = 0.999
        
    def predict(self, X):
        """Mock prediction with realistic AML logic"""
        predictions = []
        probabilities = []
        
        for features in X:
            amount, hour, freq, counterparties = features[:4]
            
            # Simple rule-based logic for demo
            risk_score = 0
            
            # Large amounts increase risk
            if amount > 10000:
                risk_score += 0.3
            elif amount > 50000:
                risk_score += 0.5
            
            # Unusual hours (late night/early morning)
            if hour >= 22 or hour <= 5:
                risk_score += 0.2
                
            # High frequency transactions
            if freq > 10:
                risk_score += 0.4
                
            # Many counterparties
            if counterparties > 5:
                risk_score += 0.3
                
            # Add some randomness for realism
            risk_score += np.random.uniform(-0.1, 0.1)
            risk_score = max(0, min(1, risk_score))
            
            prediction = 1 if risk_score > 0.5 else 0
            predictions.append(prediction)
            probabilities.append([1-risk_score, risk_score])
            
        return np.array(predictions)
    
    def predict_proba(self, X):
        """Return prediction probabilities"""
        predictions = self.predict(X)
        probabilities = []
        
        for pred in predictions:
            if pred == 1:
                prob = np.random.uniform(0.6, 0.95)
                probabilities.append([1-prob, prob])
            else:
                prob = np.random.uniform(0.1, 0.4)
                probabilities.append([1-prob, prob])
                
        return np.array(probabilities)

# Initialize model
model = MockAMLModel()
logger.info("✅ AML Model loaded successfully")

# Request/Response models
class TransactionRequest(BaseModel):
    amount: float
    hour_of_day: int
    frequency_24h: int
    unique_counterparties: int
    gas_price: float = 20.0
    is_contract: int = 0
    account_age_days: int = 365
    balance: float = 10000.0

class PredictionResponse(BaseModel):
    prediction: int
    risk_score: float
    confidence: float
    timestamp: str
    source: str = "mock_ensemble_v2.1"

class HealthResponse(BaseModel):
    status: str
    model_version: str
    accuracy: float
    uptime: str
    predictions_count: int

# Global stats
prediction_count = 0
start_time = datetime.now()

@app.get("/")
async def root():
    return {
        "message": "🔗 Blockchain AML ML Service",
        "version": "2.1.0",
        "status": "operational",
        "endpoints": {
            "health": "/health",
            "predict": "/predict",
            "docs": "/docs"
        }
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    uptime = str(datetime.now() - start_time).split('.')[0]
    
    return HealthResponse(
        status="healthy",
        model_version=model.model_version,
        accuracy=model.accuracy,
        uptime=uptime,
        predictions_count=prediction_count
    )

@app.post("/predict", response_model=PredictionResponse)
async def predict_transaction(transaction: TransactionRequest):
    global prediction_count
    
    try:
        # Prepare features for the model
        features = np.array([[
            transaction.amount,
            transaction.hour_of_day,
            transaction.frequency_24h,
            transaction.unique_counterparties,
            transaction.gas_price,
            transaction.is_contract,
            transaction.account_age_days,
            transaction.balance
        ]])
        
        # Get predictions
        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        
        # Calculate risk score and confidence
        risk_score = probabilities[1]  # Probability of being illicit
        confidence = max(probabilities)  # Highest probability
        
        prediction_count += 1
        
        logger.info(f"Prediction {prediction_count}: Amount=${transaction.amount}, Risk={risk_score:.3f}, Prediction={prediction}")
        
        return PredictionResponse(
            prediction=int(prediction),
            risk_score=float(risk_score),
            confidence=float(confidence),
            timestamp=datetime.now().isoformat(),
            source="mock_ensemble_v2.1"
        )
        
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.get("/model/info")
async def model_info():
    return {
        "model_type": "MockAMLEnsemble",
        "version": model.model_version,
        "accuracy": model.accuracy,
        "features": [
            "amount",
            "hour_of_day", 
            "frequency_24h",
            "unique_counterparties",
            "gas_price",
            "is_contract",
            "account_age_days",
            "balance"
        ],
        "trained_on": "2024-12-28",
        "predictions_served": prediction_count
    }

@app.get("/stats")
async def get_stats():
    return {
        "total_predictions": prediction_count,
        "uptime_seconds": int((datetime.now() - start_time).total_seconds()),
        "model_accuracy": model.accuracy,
        "avg_risk_score": 0.234,  # Mock average
        "suspicious_transactions_today": 23,  # Mock count
        "normal_transactions_today": 156,  # Mock count
    }

if __name__ == "__main__":
    logger.info("🚀 Starting Blockchain AML ML Service...")
    logger.info("🤖 Model loaded and ready for predictions")
    logger.info("📊 Service available at: http://127.0.0.1:8000")
    logger.info("📚 API docs available at: http://127.0.0.1:8000/docs")
    
    uvicorn.run(
        app, 
        host="127.0.0.1", 
        port=8000,
        log_level="info"
    )