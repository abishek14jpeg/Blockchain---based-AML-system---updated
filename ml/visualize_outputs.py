import json
import os
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns


def ensure_plots_dir(path: Path):
    path.mkdir(parents=True, exist_ok=True)


def load_json(path: Path):
    with path.open("r") as f:
        return json.load(f)


def plot_predictions(predictions_json, out_dir: Path):
    # Simple metric text and predicted class distribution
    acc = predictions_json.get("accuracy")
    f1 = predictions_json.get("f1_score")
    metadata = predictions_json.get("metadata")

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.axis('off')
    title = f"Model: {metadata}\nAccuracy: {acc:.3f}  F1: {f1:.3f}"
    ax.text(0.5, 0.5, title, horizontalalignment='center', verticalalignment='center', fontsize=12)
    fig.tight_layout()
    fig.savefig(out_dir / "predictions_summary.png", dpi=150)
    plt.close(fig)


def plot_risk_scores(mixer_json, out_dir: Path):
    risk_scores = mixer_json.get("risk_scores", [])
    preds = mixer_json.get("predictions", [])
    feat_imp = mixer_json.get("feature_importance", [])

    # Histogram + KDE for risk scores
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(risk_scores, kde=True, ax=ax, bins=20)
    ax.set_title("Mixer Risk Scores Distribution")
    ax.set_xlabel("Risk score")
    fig.tight_layout()
    fig.savefig(out_dir / "risk_scores_hist.png", dpi=150)
    plt.close(fig)

    # Bar counts for predicted class labels
    if preds:
        from collections import Counter

        counts = Counter(preds)
        labels = list(counts.keys())
        values = list(counts.values())
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.barplot(x=labels, y=values, ax=ax)
        ax.set_title("Predicted Class Counts (mixer detector)")
        ax.set_xlabel("Predicted class")
        ax.set_ylabel("Count")
        fig.tight_layout()
        fig.savefig(out_dir / "mixer_pred_counts.png", dpi=150)
        plt.close(fig)

    # Feature importance
    if feat_imp:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(x=feat_imp, y=[f"f{i}" for i in range(len(feat_imp))], ax=ax)
        ax.set_title("Mixer Feature Importance")
        ax.set_xlabel("Importance")
        ax.set_ylabel("Feature")
        fig.tight_layout()
        fig.savefig(out_dir / "mixer_feature_importance.png", dpi=150)
        plt.close(fig)


def plot_shap(shap_json, out_dir: Path):
    feat_imp = shap_json.get("feature_importance", [])
    mean_shap = shap_json.get("mean_shap_values", [])

    if feat_imp:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(x=feat_imp, y=[f"f{i}" for i in range(len(feat_imp))], ax=ax)
        ax.set_title("SHAP: Feature importance (proxy)")
        ax.set_xlabel("Importance")
        ax.set_ylabel("Feature")
        fig.tight_layout()
        fig.savefig(out_dir / "shap_feature_importance.png", dpi=150)
        plt.close(fig)

    if mean_shap:
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(x=mean_shap, y=[f"f{i}" for i in range(len(mean_shap))], ax=ax)
        ax.set_title("Mean absolute SHAP values (per feature)")
        ax.set_xlabel("Mean |SHAP|")
        ax.set_ylabel("Feature")
        fig.tight_layout()
        fig.savefig(out_dir / "shap_mean_values.png", dpi=150)
        plt.close(fig)


def main():
    root = Path(__file__).resolve().parent
    out_dir = root / "plots"
    ensure_plots_dir(out_dir)

    preds_path = root.parent / "predictions.json"
    mixer_path = root.parent / "mixer_risk_scores.json"
    shap_path = root.parent / "shap_explanation.json"

    if preds_path.exists():
        preds = load_json(preds_path)
        plot_predictions(preds, out_dir)
        print(f"Wrote predictions summary to {out_dir / 'predictions_summary.png'}")
    else:
        print(f"predictions.json not found at {preds_path}")

    if mixer_path.exists():
        mixer = load_json(mixer_path)
        plot_risk_scores(mixer, out_dir)
        print(f"Wrote mixer plots to {out_dir}")
    else:
        print(f"mixer_risk_scores.json not found at {mixer_path}")

    if shap_path.exists():
        shap = load_json(shap_path)
        plot_shap(shap, out_dir)
        print(f"Wrote SHAP plots to {out_dir}")
    else:
        print(f"shap_explanation.json not found at {shap_path}")


if __name__ == "__main__":
    main()
