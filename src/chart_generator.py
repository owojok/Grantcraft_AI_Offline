# src/chart_generator.py
import matplotlib.pyplot as plt
import numpy as np
import os
from datetime import datetime

def generate_funding_chart(score, reasons, output_path="outputs/funding_chart.png"):
    """Generate a simple funding probability chart"""
    
    # Create figure and subplots — all regular (non-polar)
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Grant Proposal Analysis Summary', fontsize=16, fontweight='bold')
    
    # 1. Score gauge (bar chart version)
    create_score_gauge(ax1, score)
    
    # 2. Score breakdown
    create_score_breakdown(ax2, score, reasons)
    
    # 3. Improvement areas
    create_improvement_chart(ax3, reasons)
    
    # 4. Comparison with benchmarks
    create_benchmark_comparison(ax4, score)
    
    plt.tight_layout()
    
    # Ensure output directory exists
    output_dir = os.path.dirname(output_path) or "outputs"
    os.makedirs(output_dir, exist_ok=True)
    
    # Save and close
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return output_path


def create_score_gauge(ax, score):
    """Create a gauge chart for the overall score (bar chart version for compatibility)"""
    categories = ['Score']
    values = [score]
    color = '#DC143C' if score < 20 else '#FF6347' if score < 40 else '#DAA520' if score < 60 else '#4682B4' if score < 80 else '#2E8B57'
    
    bars = ax.bar(categories, values, color=color, alpha=0.8, width=0.5)
    
    # Add score text on bar
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height/2,
               f'{score}%', ha='center', va='center', 
               fontsize=16, fontweight='bold', color='white')
    
    ax.set_ylim(0, 100)
    ax.set_ylabel('Funding Probability (%)')
    ax.set_title('Overall Score', fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    
    # Add color bands as background
    ax.axhspan(0, 20, alpha=0.1, color='red', label='Poor (0-20%)')
    ax.axhspan(20, 40, alpha=0.1, color='orange', label='Fair (20-40%)')
    ax.axhspan(40, 60, alpha=0.1, color='yellow', label='Average (40-60%)')
    ax.axhspan(60, 80, alpha=0.1, color='lightblue', label='Good (60-80%)')
    ax.axhspan(80, 100, alpha=0.1, color='lightgreen', label='Excellent (80-100%)')
    
    ax.legend(loc='upper right', fontsize=9)


def create_score_breakdown(ax, score, reasons):
    """Create score breakdown chart"""
    positive = len([r for r in reasons if '[+' in r])
    negative = len([r for r in reasons if '[-' in r])
    neutral = len([r for r in reasons if '[~' in r])
    
    categories = ['Strengths', 'Weaknesses', 'Neutral']
    values = [positive, negative, neutral]
    colors = ['#2E8B57', '#DC143C', '#DAA520']
    
    bars = ax.bar(categories, values, color=colors, alpha=0.7)
    
    # Add value labels
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
               f'{value}', ha='center', va='bottom', fontweight='bold')
    
    ax.set_ylabel('Count')
    ax.set_title('Analysis Categories', fontweight='bold')
    ax.set_ylim(0, max(values) + 1 if values else 1)


def create_improvement_chart(ax, reasons):
    """Create improvement priorities chart"""
    improvements = []
    for reason in reasons:
        if '[-]' in reason and '→' in reason:
            parts = reason.split('→')
            if len(parts) > 1:
                impact = parts[1].strip().replace('%', '').replace('-', '').replace('+', '')
                try:
                    impact_val = int(impact)
                    area = parts[0].replace('[-]', '').strip()[:20]
                    improvements.append((area, impact_val))
                except ValueError:
                    pass
    
    if not improvements:
        improvements = [('Overall Enhancement', 15), ('Structure', 10), ('Content', 8)]
    
    improvements = sorted(improvements, key=lambda x: x[1], reverse=True)[:5]
    
    areas = [imp[0] for imp in improvements]
    impacts = [imp[1] for imp in improvements]
    
    colors = ['#DC143C' if imp > 15 else '#FF6347' if imp > 10 else '#DAA520' 
             for imp in impacts]
    
    bars = ax.barh(areas, impacts, color=colors, alpha=0.7)
    
    # Add value labels
    for bar, value in zip(bars, impacts):
        width = bar.get_width()
        ax.text(width + 0.5, bar.get_y() + bar.get_height()/2,
               f'+{value}%', ha='left', va='center', fontweight='bold')
    
    ax.set_xlabel('Potential Impact (%)')
    ax.set_title('Top Improvement Priorities', fontweight='bold')
    ax.set_xlim(0, max(impacts) + 5 if impacts else 20)


def create_benchmark_comparison(ax, score):
    """Create benchmark comparison chart"""
    categories = ['Your\nProposal', 'Poor\n(Bottom 25%)', 'Average\n(Middle 50%)', 'Excellent\n(Top 25%)']
    scores = [score, 25, 50, 85]
    colors = ['red', '#DC143C', '#DAA520', '#2E8B57']
    
    bars = ax.bar(categories, scores, color=colors, alpha=0.7)
    
    # Add value labels
    for bar, value in zip(bars, scores):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 1,
               f'{value}%', ha='center', va='bottom', fontweight='bold')
    
    ax.set_ylabel('Score (%)')
    ax.set_title('Benchmark Comparison', fontweight='bold')
    ax.set_ylim(0, 100)
    ax.axhline(y=score, color='red', linestyle='--', alpha=0.5, label='Your Score')
    ax.legend()


def create_simple_progress_chart(score, title="Funding Probability", output_path="outputs/simple_chart.png"):
    """Create a simple progress chart"""
    fig, ax = plt.subplots(1, 1, figsize=(8, 6))
    
    width = 0.8
    height = 0.3
    
    # Background
    ax.add_patch(plt.Rectangle((0.1, 0.4), width, height, 
                              facecolor='lightgray', edgecolor='black'))
    
    # Progress fill
    progress_width = width * (score / 100)
    color = '#2E8B57' if score > 70 else '#DAA520' if score > 40 else '#DC143C'
    
    ax.add_patch(plt.Rectangle((0.1, 0.4), progress_width, height, 
                              facecolor=color, edgecolor='black', alpha=0.8))
    
    # Score text
    ax.text(0.5, 0.55, f'{score}%', ha='center', va='center', 
            fontsize=24, fontweight='bold', color='white')
    
    # Title
    ax.text(0.5, 0.8, title, ha='center', va='center', 
            fontsize=16, fontweight='bold')
    
    # Status text
    if score > 70:
        status = "Excellent - High funding potential"
        status_color = '#2E8B57'
    elif score > 50:
        status = "Good - Moderate improvements needed"
        status_color = '#4682B4'
    elif score > 30:
        status = "Average - Significant improvements needed"
        status_color = '#DAA520'
    else:
        status = "Needs Work - Major revision required"
        status_color = '#DC143C'
    
    ax.text(0.5, 0.2, status, ha='center', va='center', 
            fontsize=12, color=status_color, fontweight='bold')
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    plt.tight_layout()
    
    # Save chart
    output_dir = os.path.dirname(output_path) or "outputs"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return output_path


def create_radar_chart(features, output_path="outputs/radar_chart.png"):
    """Create a radar chart for key features — now with safety check"""
    categories = [
        'Methodology',
        'Impact',
        'Alignment', 
        'Structure',
        'Readability',
        'Timeline',
        'Risk Level'
    ]
    
    values = [
        min(features.get('methodology_density', 0) / 4, 1),
        min(features.get('impact_density', 0) / 4, 1),
        min(features.get('funder_alignment_score', 0) / 10, 1),
        min(features.get('heading_count', 0) / 12, 1),
        features.get('flesch_reading_ease', 50) / 100,
        features.get('timeline_richness', 0),
        1 - min(features.get('risk_indicator_ratio', 0) / 3, 1)
    ]
    
    N = len(categories)
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]
    values += values[:1]
    
    # Create polar subplot explicitly
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection='polar'))
    
    ax.plot(angles, values, 'o-', linewidth=2, color='#4682B4', alpha=0.8)
    ax.fill(angles, values, alpha=0.25, color='#4682B4')
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=10)
    ax.set_ylim(0, 1)
    ax.set_title('Feature Profile', fontweight='bold', pad=20, fontsize=14)
    ax.grid(True)
    
    plt.tight_layout()
    
    output_dir = os.path.dirname(output_path) or "outputs"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return output_path


# --- Other chart functions unchanged (timeline, budget, risk, dashboard) ---
# They don't use polar plots → no changes needed

def create_timeline_chart(milestones, output_path="outputs/timeline_chart.png"):
    if not milestones:
        milestones = [
            ("Project Start", 0),
            ("Literature Review", 2),
            ("Data Collection", 4),
            ("Analysis", 8),
            ("Report Writing", 10),
            ("Project End", 12)
        ]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    names = [m[0] for m in milestones]
    months = [m[1] for m in milestones]
    
    ax.scatter(months, [1]*len(months), s=100, c='#4682B4', alpha=0.7, zorder=3)
    ax.plot(months, [1]*len(months), 'b-', alpha=0.5, linewidth=2)
    
    for i, (name, month) in enumerate(milestones):
        ax.annotate(name, (month, 1), xytext=(0, 20 if i % 2 == 0 else -30), 
                   textcoords='offset points', ha='center', va='bottom' if i % 2 == 0 else 'top',
                   fontsize=9, bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.7))
    
    ax.set_xlim(min(months) - 1, max(months) + 1)
    ax.set_ylim(0.5, 1.5)
    ax.set_xlabel('Timeline (Months)', fontsize=12)
    ax.set_title('Project Timeline', fontweight='bold', fontsize=14)
    ax.grid(True, alpha=0.3)
    ax.set_yticks([])
    
    plt.tight_layout()
    
    output_dir = os.path.dirname(output_path) or "outputs"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return output_path


def create_budget_breakdown_chart(budget_items, output_path="outputs/budget_chart.png"):
    if not budget_items:
        budget_items = [
            ("Personnel", 60),
            ("Equipment", 20),
            ("Travel", 8),
            ("Supplies", 7),
            ("Other", 5)
        ]
    
    fig, ax = plt.subplots(figsize=(8, 8))
    labels = [item[0] for item in budget_items]
    sizes = [item[1] for item in budget_items]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
                                     startangle=90, textprops={'fontsize': 10})
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax.set_title('Budget Breakdown', fontweight='bold', fontsize=14, pad=20)
    
    plt.tight_layout()
    
    output_dir = os.path.dirname(output_path) or "outputs"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return output_path


def create_risk_assessment_chart(risks, output_path="outputs/risk_chart.png"):
    if not risks:
        risks = [
            ("Technical Risk", 3, 4),
            ("Financial Risk", 2, 3),
            ("Schedule Risk", 4, 2),
            ("Resource Risk", 2, 2),
            ("Market Risk", 3, 3)
        ]
    
    fig, ax = plt.subplots(figsize=(10, 8))
    risk_names = [r[0] for r in risks]
    probability = [r[1] for r in risks]
    impact = [r[2] for r in risks]
    
    colors = []
    for p, i in zip(probability, impact):
        risk_score = p * i
        if risk_score >= 12:
            colors.append('#DC143C')
        elif risk_score >= 6:
            colors.append('#DAA520')
        else:
            colors.append('#2E8B57')
    
    scatter = ax.scatter(probability, impact, s=[p*i*20 for p, i in zip(probability, impact)], 
                        c=colors, alpha=0.7, edgecolors='black', linewidth=1)
    
    for i, name in enumerate(risk_names):
        ax.annotate(name, (probability[i], impact[i]), xytext=(5, 5), 
                   textcoords='offset points', fontsize=9)
    
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xlabel('Probability', fontsize=12)
    ax.set_ylabel('Impact', fontsize=12)
    ax.set_title('Risk Assessment Matrix', fontweight='bold', fontsize=14)
    ax.grid(True, alpha=0.3)
    
    ax.axhspan(4, 5, xmin=0.6, xmax=1, alpha=0.1, color='red')
    ax.axvspan(4, 5, ymin=0.6, ymax=1, alpha=0.1, color='red')
    ax.axhspan(2, 4, xmin=0.2, xmax=0.8, alpha=0.1, color='orange')
    ax.axvspan(2, 4, ymin=0.2, ymax=0.8, alpha=0.1, color='orange')
    
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#DC143C', markersize=10, label='High Risk'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#DAA520', markersize=10, label='Medium Risk'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#2E8B57', markersize=10, label='Low Risk')
    ]
    ax.legend(handles=legend_elements, loc='upper left')
    
    plt.tight_layout()
    
    output_dir = os.path.dirname(output_path) or "outputs"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return output_path


def create_multi_chart_dashboard(score, reasons, features, output_path="outputs/dashboard.png"):
    """Create comprehensive dashboard with multiple charts"""
    fig = plt.figure(figsize=(16, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    
    # Chart 1: Score gauge (bar chart)
    ax1 = fig.add_subplot(gs[0, 0])
    create_score_gauge(ax1, score)
    
    # Chart 2: Score breakdown
    ax2 = fig.add_subplot(gs[0, 1])
    create_score_breakdown(ax2, score, reasons)
    
    # Chart 3: Improvement areas
    ax3 = fig.add_subplot(gs[0, 2])
    create_improvement_chart(ax3, reasons)
    
    # Chart 4: Benchmark comparison
    ax4 = fig.add_subplot(gs[1, 0])
    create_benchmark_comparison(ax4, score)
    
    # Chart 5: Feature comparison
    ax5 = fig.add_subplot(gs[1, 1:])
    create_feature_bar_chart(ax5, features)
    
    # Chart 6: Progress timeline
    ax6 = fig.add_subplot(gs[2, :])
    create_progress_timeline(ax6, score)
    
    fig.suptitle('Grant Proposal Analysis Dashboard', fontsize=18, fontweight='bold', y=0.98)
    
    output_dir = os.path.dirname(output_path) or "outputs"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return output_path


def create_feature_bar_chart(ax, features):
    feature_names = [
        'Methodology',
        'Impact',
        'Alignment',
        'Structure',
        'Readability',
        'Timeline'
    ]
    
    feature_values = [
        min(features.get('methodology_density', 0) * 25, 100),
        min(features.get('impact_density', 0) * 25, 100),
        min(features.get('funder_alignment_score', 0) * 10, 100),
        min(features.get('heading_count', 0) * 8, 100),
        features.get('flesch_reading_ease', 50),
        features.get('timeline_richness', 0) * 100
    ]
    
    y_pos = np.arange(len(feature_names))
    colors = ['#2E8B57' if v > 70 else '#DAA520' if v > 40 else '#DC143C' for v in feature_values]
    
    bars = ax.barh(y_pos, feature_values, color=colors, alpha=0.7)
    
    for i, (bar, value) in enumerate(zip(bars, feature_values)):
        width = bar.get_width()
        ax.text(width + 1, bar.get_y() + bar.get_height()/2, 
               f'{value:.0f}%', ha='left', va='center', fontweight='bold')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(feature_names)
    ax.set_xlabel('Score (%)')
    ax.set_title('Key Features Analysis', fontweight='bold')
    ax.set_xlim(0, 110)
    ax.grid(axis='x', alpha=0.3)


def create_progress_timeline(ax, score):
    stages = ['Initial', 'After Basic\nImprovements', 'After Major\nRevisions', 'Final Optimized']
    scores = [score, min(score + 15, 100), min(score + 25, 100), min(score + 35, 100)]
    
    ax.plot(stages, scores, 'o-', linewidth=3, markersize=8, color='#4682B4', alpha=0.8)
    ax.fill_between(stages, scores, alpha=0.3, color='#4682B4')
    
    for i, (stage, score_val) in enumerate(zip(stages, scores)):
        ax.annotate(f'{score_val}%', (i, score_val), xytext=(0, 10), 
                   textcoords='offset points', ha='center', va='bottom',
                   fontweight='bold', fontsize=10)
    
    ax.set_ylim(0, 100)
    ax.set_ylabel('Funding Probability (%)')
    ax.set_title('Improvement Potential Timeline', fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.tick_params(axis='x', rotation=45)


# Backward compatibility
def generate_basic_chart(score, output_path="outputs/basic_chart.png"):
    return create_simple_progress_chart(score, output_path=output_path)


if __name__ == "__main__":
    # Test the chart generation
    test_score = 75
    test_reasons = [
        "[+] Strong methodology → +20%",
        "[+] Clear impact statements → +15%",
        "[-] Weak funder alignment → -10%",
        "[~] Average readability"
    ]
    
    test_features = {
        'methodology_density': 3.2,
        'impact_density': 2.8,
        'funder_alignment_score': 6.5,
        'flesch_reading_ease': 62,
        'heading_count': 8,
        'timeline_richness': 0.7,
        'risk_indicator_ratio': 1.2
    }
    
    print("✅ Generating test charts...")
    
    chart1 = generate_funding_chart(test_score, test_reasons)
    print(f"   ✅ Main chart: {chart1}")
    
    chart2 = create_simple_progress_chart(test_score)
    print(f"   ✅ Simple chart: {chart2}")
    
    chart3 = create_radar_chart(test_features)
    print(f"   ✅ Radar chart: {chart3}")
    
    chart4 = create_multi_chart_dashboard(test_score, test_reasons, test_features)
    print(f"   ✅ Dashboard: {chart4}")
    
    print("🎉 All test charts generated successfully!")