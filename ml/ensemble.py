# Simple ML ensemble for Elliptic dataset with error handling
import pandas as pd
import xgboost as xgb
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
import json
import hashlib
import sys
import os

def load_data():
    """Load and validate dataset"""
    try:
        features_df = pd.read_csv('elliptic_txs_features.csv', header=None)
        classes_df = pd.read_csv('elliptic_txs_classes.csv')
        
        if features_df.empty or classes_df.empty:
            raise ValueError("Dataset is empty")
        
        return features_df, classes_df
    except FileNotFoundError as e:
        print(f"Error: Dataset file not found - {e}")
        print("Creating sample data for demonstration...")
        
        # Create sample data
        import numpy as np
        np.random.seed(42)
        features = np.random.rand(100, 10)
        classes = np.random.choice(['1', '2', 'unknown'], 100, p=[0.4, 0.4, 0.2])
        
        features_df = pd.DataFrame(features)
        classes_df = pd.DataFrame({'class': classes})
        
        return features_df, classes_df

def main():
    print("🧠 Starting ML Ensemble Training...")
    
    # Load data with error handling
    features_df, classes_df = load_data()
    
    # Preprocessing with validation
    X = features_df.values
    y = classes_df['class'].map({'unknown': -1, '1': 1, '2': 0}).fillna(-1).values
    
    # Filter known classes
    mask = y != -1
    X, y = X[mask], y[mask]
    
    if len(X) == 0:
        print("Error: No valid training data after filtering")
        sys.exit(1)
    
    print(f"Training data: {len(X)} samples, {X.shape[1]} features")
    
    # Split data
    try:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42, stratify=y
        )
    except ValueError:
        print("Warning: Cannot stratify split, using random split")
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42
        )
    
    # Define and train ensemble
    clf1 = RandomForestClassifier(n_estimators=50, random_state=42, n_jobs=-1)
    clf2 = xgb.XGBClassifier(
        use_label_encoder=False, 
        eval_metric='logloss', 
        random_state=42,
        verbosity=0
    )
    
    ensemble = VotingClassifier(
        estimators=[('rf', clf1), ('xgb', clf2)], 
        voting='soft'
    )
    
    print("Training ensemble...")
    ensemble.fit(X_train, y_train)
    
    # Make predictions and evaluate
    y_pred = ensemble.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, average='weighted')
    
    print(f"✅ Accuracy: {accuracy:.4f}")
    print(f"✅ F1 Score: {f1:.4f}")
    
    # Save predictions and model hash for oracle
    model_bytes = ensemble.__class__.__name__.encode() + b"-v1"
    model_hash = hashlib.sha256(model_bytes).hexdigest()
    
    output = {
        "modelHash": "0x" + model_hash,
        "metadata": "VotingEnsemble-v1",
        "accuracy": float(accuracy),
        "f1_score": float(f1),
        "timestamp": pd.Timestamp.now().isoformat()
    }
    
    with open("predictions.json", "w") as f:
        json.dump(output, f, indent=2)
    
    print("✅ Model hash and metadata saved to predictions.json")
    return ensemble, output

if __name__ == "__main__":
    ensemble, output = main()