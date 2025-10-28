# Mixer Detection Module (Decision Tree) with error handling
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import numpy as np
import json
import hashlib

def load_data():
    """Load and validate data for mixer detection"""
    try:
        features_df = pd.read_csv('elliptic_txs_features.csv', header=None)
        classes_df = pd.read_csv('elliptic_txs_classes.csv')
        
        if features_df.empty or classes_df.empty:
            raise ValueError("Dataset is empty")
        
        return features_df, classes_df
    except FileNotFoundError:
        print("Creating sample data for mixer detection demo...")
        # Create sample data with mixer labels
        np.random.seed(42)
        features = np.random.rand(100, 8)  # Use 8 features for mixer detection
        classes = np.random.choice(['normal', 'mixer'], 100, p=[0.8, 0.2])
        
        features_df = pd.DataFrame(features)
        classes_df = pd.DataFrame({'class': classes})
        
        return features_df, classes_df

def main():
    print("🔍 Starting Mixer Detection Training...")
    
    # Load data
    features_df, classes_df = load_data()
    
    # Use first 8 features for mixer detection
    X = features_df.iloc[:, :8].values
    
    # Create binary labels: 1 if mixer, 0 if normal/other
    y = (classes_df['class'] == 'mixer').astype(int).values
    
    print(f"Training data: {len(X)} samples, {X.shape[1]} features")
    print(f"Mixer transactions: {sum(y)} ({sum(y)/len(y)*100:.1f}%)")
    
    try:
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42, stratify=y
        )
    except ValueError:
        print("Warning: Cannot stratify (insufficient mixer samples), using random split")
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42
        )
    
    # Train decision tree
    clf = DecisionTreeClassifier(max_depth=4, random_state=42, min_samples_leaf=5)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    
    print("📊 Classification Results:")
    print(classification_report(y_test, y_pred, target_names=['Normal', 'Mixer']))
    
    # Output risk scores for each transaction
    risk_scores = clf.predict_proba(X_test)[:, 1]  # Probability of being a mixer
    
    # Save results
    results = {
        'risk_scores': risk_scores.tolist(),
        'predictions': y_pred.tolist(),
        'model_hash': '0x' + hashlib.sha256(b'MixerDetector-v1').hexdigest(),
        'feature_importance': clf.feature_importances_.tolist()
    }
    
    with open('mixer_risk_scores.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("✅ Risk scores saved to mixer_risk_scores.json")
    return clf, results

if __name__ == "__main__":
    clf, results = main()
