# src/chart_generator.py
import matplotlib.pyplot as plt
import numpy as np
import os
from datetime import datetime

def generate_funding_chart(score, reasons, save_path="outputs/funding_analysis_chart.png"):
    """
    Generate a simple funding analysis chart
    
    Args:
        score (int): Funding probability score (0-100)
        reasons (list): List of analysis reasons
        save_path (str): Path to save the chart
        
    Returns:
        str: Path to generated chart
    """
    
    try:
        # Ensure output directory exists
        os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else "outputs", exist_ok=True)
        
        # Create figure with subplots
        fig = plt.figure(figsize=(14, 10))
        gs = fig.add_gridspec(2, 3, hspace=0.4, wspace=0.3)
        
        # Panel 1: Score gauge
        ax1 = fig.add_subplot(gs[0, 0])
        create_score_bar(ax1, score)
        
        # Panel 2: Score breakdown
        ax2 = fig.add_subplot(gs[0, 1])
        create_score_breakdown(ax2, score)
        
        # Panel 3: Risk vs Confidence
        ax3 = fig.add_subplot(gs[0, 2])
        create_risk_confidence_simple(ax3, reasons)
        
        # Panel 4: Recommendations (spans bottom row)
        ax4 = fig.add_subplot(gs[1, :])
        create_recommendations_chart(ax4, reasons, score)
        
        # Main title
        fig.suptitle('Grant Proposal Funding Analysis', fontsize=16, fontweight='bold', y=0.95)
        
        # Add timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        fig.text(0.99, 0.01, f'Generated: {timestamp}', ha='right', va='bottom', 
                fontsize=8, style='italic', color='gray')
        
        # Save chart
        plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        return save_path
        
    except Exception as e:
        print(f"Error generating chart: {e}")
        return None

def create_score_bar(ax, score):
    """Create a simple score bar chart"""
    # Define color based on score
    if score >= 80:
        color = '#2E8B57'  # Green
        level = 'Excellent'
    elif score >= 60:
        color = '#4682B4'  # Blue
        level = 'Good'
    elif score >= 40:
        color = '#DAA520'  # Gold
        level = 'Fair'
    elif score >= 20:
        color = '#FF6347'  # Orange
        level = 'Poor'
    else:
        color = '#DC143C'  # Red
        level = 'Very Poor'
    
    # Create horizontal bar
    ax.barh(['Funding\nProbability'], [score], color=color, alpha=0.7, height=0.3)
    ax.set_xlim(0, 100)
    ax.set_xlabel('Score (%)')
    ax.set_title('Overall Score', fontweight='bold')
    
    # Add score text
    ax.text(score/2, 0, f'{score}%\n{level}', ha='center', va='center', 
            fontweight='bold', color='white', fontsize=12)
    
    # Add background grid
    ax.grid(axis='x', alpha=0.3)

def create_score_breakdown(ax, score):
    """Create score breakdown pie chart"""
    # Simple breakdown based on score
    if score >= 70:
        strengths = 70
        improvements = 30
        colors = ['#2E8B57', '#FFA500']
        labels = ['Strengths', 'Areas for Improvement']
    elif score >= 40:
        strengths = 50
        improvements = 50
        colors = ['#4682B4', '#FF6347']
        labels = ['Strengths', 'Areas for Improvement']
    else:
        strengths = 30
        improvements = 70
        colors = ['#DAA520', '#DC143C']
        labels = ['Strengths', 'Critical Issues']
    
    sizes = [strengths, improvements]
    
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors, 
                                     autopct='%1.0f%%', startangle=90)
    
    ax.set_title('Score Composition', fontweight='bold')

def create_risk_confidence_simple(ax, reasons):
    """Create simple risk vs confidence visualization"""
    # Analyze reasons to determine risk and confidence
    risk_indicators = sum(1 for reason in reasons if '[-]' in reason or 'weak' in reason.lower())
    positive_indicators = sum(1 for reason in reasons if '[+]' in reason or '[++]' in reason)
    
    # Normalize to 0-10 scale
    risk_level = min(risk_indicators * 2, 10)
    confidence_level = min(positive_indicators * 1.5, 10)
    
    categories = ['Risk Level', 'Confidence Level']
    values = [risk_level, confidence_level]
    colors = ['#DC143C', '#2E8B57']
    
    bars = ax.bar(categories, values, color=colors, alpha=0.7)
    ax.set_ylim(0, 10)
    ax.set_ylabel('Level (0-10)')
    ax.set_title('Risk vs Confidence', fontweight='bold')
    
    # Add value labels
    for bar, value in zip(bars, values):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
               f'{value:.1f}', ha='center', va='bottom', fontweight='bold')

def create_recommendations_chart(ax, reasons, score):
    """Create recommendations visualization"""
    # Extract positive and negative reasons
    positive_reasons = [r for r in reasons if '[+]' in r or '[++]' in r]
    negative_reasons = [r for r in reasons if '[-]' in r]
    
    # Prepare data for horizontal bar chart
    categories = []
    values = []
    colors = []
    
    # Add top positive factors
    for reason in positive_reasons[:5]:
        if '→' in reason:
            category = reason.split('→')[0].replace('[+]', '').replace('[++]', '').strip()
            impact = reason.split('→')[1].replace('%', '').strip()
            try:
                impact_value = int(impact.replace('+', ''))
                categories.append(category[:30] + '...' if len(category) > 30 else category)
                values.append(impact_value)
                colors.append('#2E8B57')
            except:
                pass
    
    # Add top negative factors
    for reason in negative_reasons[:5]:
        if '→' in reason:
            category = reason.split('→')[0].replace('[-]', '').strip()
            impact = reason.split('→')[1].replace('%', '').strip()
            try:
                impact_value = abs(int(impact.replace('-', '')))
                categories.append(category[:30] + '...' if len(category) > 30 else category)
                values.append(-impact_value)  # Negative for display
                colors.append('#DC143C')
            except:
                pass
    
    if categories and values:
        # Create horizontal bar chart
        y_pos = np.arange(len(categories))
        bars = ax.barh(y_pos, values, color=colors, alpha=0.7)
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(categories, fontsize=9)
        ax.set_xlabel('Impact (%)')
        ax.set_title('Key Factors Analysis', fontweight='bold')
        ax.grid(axis='x', alpha=0.3)
        
        # Add value labels
        for bar, value in zip(bars, values):
            width = bar.get_width()
            ax.text(width + (1 if width > 0 else -1), bar.get_y() + bar.get_height()/2,
                   f'{abs(value):+.0f}%', ha='left' if width > 0 else 'right', 
                   va='center', fontsize=9, fontweight='bold')
    else:
        # Fallback: simple text display
        ax.text(0.5, 0.5, f'Overall Score: {score}%\n\nKey Insights:\n' + 
                '\n'.join([r[:60] + '...' if len(r) > 60 else r for r in reasons[:5]]),
                ha='center', va='center', fontsize=10, 
                bbox=dict(boxstyle="round,pad=0.5", facecolor='lightgray', alpha=0.8))
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        ax.set_title('Analysis Summary', fontweight='bold')

def create_simple_dashboard(text_length, score, features, save_path="outputs/simple_dashboard.png"):
    """
    Create a simple dashboard when advanced features are not available
    
    Args:
        text_length (int): Length of the proposal text
        score (int): Funding probability score
        features (dict): Basic features dictionary
        save_path (str): Path to save the dashboard
        
    Returns:
        str: Path to generated dashboard
    """
    
    try:
        # Ensure output directory exists
        os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else "outputs", exist_ok=True)
        
        # Create figure
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 8))
        
        # Panel 1: Score gauge
        create_score_bar(ax1, score)
        
        # Panel 2: Document metrics
        metrics = ['Word Count', 'Score', 'Readability']
        values = [min(text_length/50, 100), score, 
                 features.get('flesch_reading_ease', 50)]
        
        bars = ax2.bar(metrics, values, color=['#4682B4', '#2E8B57', '#DAA520'], alpha=0.7)
        ax2.set_ylabel('Score/Count')
        ax2.set_title('Document Metrics', fontweight='bold')
        ax2.grid(axis='y', alpha=0.3)
        
        # Add value labels
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 1,
                    f'{value:.0f}', ha='center', va='bottom', fontweight='bold')
        
        # Panel 3: Quality indicators
        quality_aspects = ['Methodology', 'Impact', 'Structure', 'Clarity']
        quality_scores = [
            min(features.get('methodology_density', 1) * 20, 100),
            min(features.get('impact_density', 1) * 20, 100),
            features.get('heading_count', 5) * 10,
            features.get('flesch_reading_ease', 50)
        ]
        
        ax3.barh(quality_aspects, quality_scores, 
                color=['#E74C3C', '#F39C12', '#3498DB', '#2ECC71'], alpha=0.7)
        ax3.set_xlim(0, 100)
        ax3.set_xlabel('Quality Score (%)')
        ax3.set_title('Quality Assessment', fontweight='bold')
        ax3.grid(axis='x', alpha=0.3)
        
        # Panel 4: Recommendation summary
        if score >= 70:
            rec_text = "✅ STRONG PROPOSAL\n\n• Minor refinements suggested\n• Good funding potential\n• Focus on presentation"
            color = '#2E8B57'
        elif score >= 50:
            rec_text = "⚠️ AVERAGE PROPOSAL\n\n• Significant improvements needed\n• Moderate funding potential\n• Strengthen methodology"
            color = '#F39C12'
        else:
            rec_text = "❌ WEAK PROPOSAL\n\n• Major revision required\n• Low funding potential\n• Restructure completely"
            color = '#E74C3C'
        
        ax4.text(0.5, 0.5, rec_text, ha='center', va='center', fontsize=12,
                bbox=dict(boxstyle="round,pad=0.5", facecolor=color, alpha=0.2))
        ax4.set_xlim(0, 1)
        ax4.set_ylim(0, 1)
        ax4.axis('off')
        ax4.set_title('Overall Assessment', fontweight='bold')
        
        # Main title
        plt.suptitle('Grant Proposal Analysis Dashboard', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        # Save dashboard
        plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        
        return save_path
        
    except Exception as e:
        print(f"Error generating simple dashboard: {e}")
        return None

# Test function
if __name__ == "__main__":
    # Test chart generation
    sample_reasons = [
        "[+] Strong methodology section → +20%",
        "[+] Clear impact statements → +15%",
        "[-] Timeline needs more detail → -10%",
        "[+] Good team composition → +10%"
    ]
    
    chart_path = generate_funding_chart(75, sample_reasons)
    if chart_path:
        print(f"✅ Test chart generated: {chart_path}")
    else:
        print("❌ Chart generation failed")
    
    # Test simple dashboard
    sample_features = {
        'methodology_density': 2.5,
        'impact_density': 2.0,
        'flesch_reading_ease': 65,
        'heading_count': 8
    }
    
    dashboard_path = create_simple_dashboard(2500, 75, sample_features)
    if dashboard_path:
        print(f"✅ Test dashboard generated: {dashboard_path}")
    else:
        print("❌ Dashboard generation failed")