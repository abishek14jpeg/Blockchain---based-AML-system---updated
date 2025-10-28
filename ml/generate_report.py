import json
from pathlib import Path


def load_json(path: Path):
    if not path.exists():
        return None
    with path.open() as f:
        return json.load(f)


def img_tag(path: Path):
    return f'<img src="{path.name}" alt="{path.name}" style="max-width:100%; height:auto; margin:10px 0;"/>'


def main():
    root = Path(__file__).resolve().parent
    plots = root / "plots"
    report_path = root / "report.html"

    preds = load_json(root.parent / "predictions.json")
    mixer = load_json(root.parent / "mixer_risk_scores.json")
    shap = load_json(root.parent / "shap_explanation.json")

    # Copying images to same folder is not necessary since they're already in plots/
    images = [p for p in plots.iterdir() if p.suffix.lower() in [".png", ".jpg", ".jpeg"]]

    html_parts = []
    html_parts.append("<html><head><meta charset='utf-8'><title>ML Outputs Report</title>")
    html_parts.append("<style>body{font-family:Arial,Helvetica,sans-serif; margin:24px;} .section{margin-bottom:32px;} h1{font-size:24px}</style>")
    html_parts.append("</head><body>")
    html_parts.append("<h1>ML Outputs Report</h1>")

    # Summary
    html_parts.append("<div class='section'><h2>Summary</h2>")
    if preds:
        html_parts.append(f"<p><strong>Model:</strong> {preds.get('metadata','-')}</p>")
        html_parts.append(f"<p><strong>Accuracy:</strong> {preds.get('accuracy','-')}</p>")
        html_parts.append(f"<p><strong>F1 score:</strong> {preds.get('f1_score','-')}</p>")
    else:
        html_parts.append("<p>predictions.json not found.</p>")
    html_parts.append("</div>")

    # Plots section
    html_parts.append("<div class='section'><h2>Plots</h2>")
    if images:
        for img in sorted(images):
            html_parts.append(img_tag(img))
    else:
        html_parts.append("<p>No plot images found in plots/</p>")
    html_parts.append("</div>")

    # Raw JSON sections
    html_parts.append("<div class='section'><h2>Raw JSON Outputs</h2>")
    for name, content in [("predictions.json", preds), ("mixer_risk_scores.json", mixer), ("shap_explanation.json", shap)]:
        html_parts.append(f"<h3>{name}</h3>")
        if content is None:
            html_parts.append(f"<pre>{name} not found</pre>")
        else:
            pretty = json.dumps(content, indent=2)
            html_parts.append(f"<pre style='background:#f6f6f6;padding:12px;border-radius:6px'>{pretty}</pre>")

    html_parts.append("</div>")

    html_parts.append("</body></html>")

    # Write HTML file into ml/ so images (relative paths) work
    report_path.write_text('\n'.join(html_parts), encoding='utf-8')
    print(f"Wrote report to {report_path}")


if __name__ == '__main__':
    main()
