# Explainability Layer with SHAP and error handling
import pandas as pd
import xgboost as xgb
import hashlib
import json
import numpy as np

def load_data():
    """Load data with fallback to sample data"""
    try:
        features_df = pd.read_csv('elliptic_txs_features.csv', header=None)
        classes_df = pd.read_csv('elliptic_txs_classes.csv')
        return features_df, classes_df
    except FileNotFoundError:
        print("Creating sample data for explainability demo...")
        np.random.seed(42)
        features = np.random.rand(100, 10)
        classes = np.random.choice(['1', '2', 'unknown'], 100, p=[0.4, 0.4, 0.2])
        
        features_df = pd.DataFrame(features)
        classes_df = pd.DataFrame({'class': classes})
        return features_df, classes_df

def main():
    print("🔍 Starting Explainability Analysis...")
    
    # Load data
    features_df, classes_df = load_data()
    
    X = features_df.values
    y = classes_df['class'].map({'unknown': -1, '1': 1, '2': 0}).fillna(-1).values
    
    # Filter known classes
    mask = y != -1
    X, y = X[mask], y[mask]
    
    if len(X) == 0:
        print("Error: No valid data for explainability analysis")
        return
    
    print(f"Analyzing {len(X)} transactions with {X.shape[1]} features")
    
    # Train model
    model = xgb.XGBClassifier(
        use_label_encoder=False, 
        eval_metric='logloss', 
        random_state=42,
        verbosity=0
    )
    model.fit(X, y)
    
    try:
        import shap
        print("Using SHAP for explainability...")
        
        # Use a smaller sample for SHAP to avoid memory issues
        sample_size = min(100, len(X))
        X_sample = X[:sample_size]
        
        explainer = shap.Explainer(model, X_sample)
        shap_values = explainer(X_sample)
        
        # Save SHAP values hash
        shap_hash = hashlib.sha256(shap_values.values.tobytes()).hexdigest()
        
        explanation_data = {
            'shap_hash': '0x' + shap_hash,
            'feature_importance': model.feature_importances_.tolist(),
            'sample_size': sample_size,
            'mean_shap_values': np.mean(np.abs(shap_values.values), axis=0).tolist()
        }
        
    except ImportError:
        print("SHAP not available, using feature importance instead...")
        
        # Fallback to feature importance
        importance_hash = hashlib.sha256(
            model.feature_importances_.tobytes()
        ).hexdigest()
        
        explanation_data = {
            'importance_hash': '0x' + importance_hash,
            'feature_importance': model.feature_importances_.tolist(),
            'method': 'xgboost_feature_importance'
        }
    
    # Save explanation data
    with open('shap_explanation.json', 'w') as f:
        json.dump(explanation_data, f, indent=2)
    
    print('✅ Explanation hash and data saved to shap_explanation.json')
    return model, explanation_data

if __name__ == "__main__":
    model, explanation_data = main()
