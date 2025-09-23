# src/advanced_dashboard.py
import matplotlib.pyplot as plt
import numpy as np
import os

def create_advanced_dashboard(text, features, score, ml_reasons, funder_theme):
    """Fallback dashboard using bar charts only — no polar plots"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Advanced Proposal Dashboard', fontsize=16, fontweight='bold')

    ax1, ax2, ax3, ax4 = axes.flatten()

    # 1. Score gauge (bar)
    from chart_generator import create_score_gauge
    create_score_gauge(ax1, score)

    # 2. Feature bar chart
    feature_names = ['Methodology', 'Impact', 'Alignment', 'Readability', 'Structure']
    feature_values = [
        min(features.get('methodology_density', 0) * 25, 100),
        min(features.get('impact_density', 0) * 25, 100),
        min(features.get('funder_alignment_score', 0) * 10, 100),
        features.get('flesch_reading_ease', 50),
        min(features.get('heading_count', 0) * 8, 100)
    ]
    colors = ['#2E8B57' if v > 70 else '#DAA520' if v > 40 else '#DC143C' for v in feature_values]
    ax2.barh(feature_names, feature_values, color=colors, alpha=0.7)
    ax2.set_title('Key Feature Scores')
    ax2.set_xlabel('Score (%)')
    ax2.grid(axis='x', alpha=0.3)

    # 3. Reasons breakdown
    positives = len([r for r in ml_reasons if '[+' in r])
    negatives = len([r for r in ml_reasons if '[-' in r])
    neutrals = len([r for r in ml_reasons if '[~' in r])
    labels = ['Strengths', 'Weaknesses', 'Neutral']
    values = [positives, negatives, neutrals]
    colors = ['#2E8B57', '#DC143C', '#DAA520']
    ax3.bar(labels, values, color=colors, alpha=0.7)
    ax3.set_title('Feedback Categories')
    ax3.set_ylabel('Count')

    # 4. Risk vs Confidence
    risk = features.get('risk_indicator_ratio', 0) * 20
    confidence = features.get('confidence_score', 0) * 100
    ax4.scatter([risk], [confidence], s=200, color='#4682B4', alpha=0.7)
    ax4.set_xlim(0, 100)
    ax4.set_ylim(0, 100)
    ax4.set_title('Risk vs Confidence')
    ax4.set_xlabel('Risk Level (Higher = Worse)')
    ax4.set_ylabel('Confidence Score (%)')
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()

    # Save
    output_path = "outputs/advanced_dashboard.png"
    os.makedirs("outputs", exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()

    return output_path