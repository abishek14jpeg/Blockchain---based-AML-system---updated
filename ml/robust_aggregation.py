# Adversarial Robustness: Robust Aggregation
import numpy as np
from scipy.stats import mode

# Example: Aggregate predictions from multiple models, resist poisoned models
# Replace with real predictions
preds = [
    np.random.randint(0, 2, 100),  # model 1
    np.random.randint(0, 2, 100),  # model 2
    np.random.randint(0, 2, 100),  # model 3 (could be poisoned)
]

# Robust aggregation: majority vote
agg_pred, _ = mode(preds, axis=0)
agg_pred = agg_pred.flatten()
print(f"Robust aggregated predictions: {agg_pred}")
