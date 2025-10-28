# Streaming Drift Handling Simulation
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Simulate streaming data
features_df = pd.read_csv('elliptic_txs_features.csv', header=None)
classes_df = pd.read_csv('elliptic_txs_classes.csv')

X = features_df.values
# Dummy: 1 if class is '1', 0 if '2', ignore 'unknown'
y = classes_df['class'].map({'unknown': -1, '1': 1, '2': 0}).values
mask = y != -1
X, y = X[mask], y[mask]

# Simulate concept drift by shuffling labels halfway
split = len(y) // 2
np.random.seed(42)
y_drift = np.copy(y)
y_drift[split:] = np.random.permutation(y_drift[split:])

clf = RandomForestClassifier(n_estimators=50, random_state=42)

# Train on first half, test on second (drifted)
clf.fit(X[:split], y[:split])
y_pred = clf.predict(X[split:])
print(f"Accuracy after drift: {accuracy_score(y[split:], y_pred):.4f}")
