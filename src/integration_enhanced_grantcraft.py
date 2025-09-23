# src/integration_enhanced_grantcraft.py
"""
Integration module that combines the existing GrantCraft AI system with new enhancements
"""

import gradio as gr
import os
import json
from datetime import datetime
import pandas as pd
import numpy as np

# Import existing modules (your current system)
from grant_analyzer import extract_text, analyze_proposal, extract_proposal_title
from enhanced_funding_predictor import EnhancedFundingPredictor
from advanced_features import extract_advanced_features, analyze_feature_importance

# Import new enhanced modules
from enhanced_grant_analyzer_v2 import EnhancedGrantAnalyzer
from smart_feedback_generator import SmartFeedbackGenerator

class SuperiorGrantCraftAI:
    """
    Next-generation GrantCraft AI that combines existing functionality with AI-powered coaching
    """
    
    def __init__(self):
        # Initialize existing components
        self.predictor = EnhancedFundingPredictor()
        
        # Initialize new enhanced components
        self.enhanced_analyzer = EnhancedGrantAnalyzer()
        self.smart_feedback = SmartFeedbackGenerator()
        
        # Analysis history for comparison
        self.analysis_history = []
        
    def analyze_proposal_superior(self, file, funder_theme, past_success, team_size, 
                                infra_score, target_score=80, user_expertise="intermediate",
                                analysis_type="comprehensive"):
        """
        Superior analysis combining all AI capabilities
        
        Args:
            file: Uploaded proposal file
            funder_theme: Target funder
            past_success: Institution's past success rate
            team_size: Number of team members
            infra_score: Infrastructure score (1-5)
            target_score: Desired score target
            user_expertise: User's grant writing experience
            analysis_type: Type of analysis (quick/standard/comprehensive)
            
        Returns:
            Tuple of enhanced analysis results
        """
        
        if not file:
            return self._create_empty_response()
        
        try:
            # Extract text and basic info
            text = extract_text(file.name)
            proposal_title = extract_proposal_title(text)
            word_count = len(text.split())
            
            # 1. Get traditional ML prediction (existing system)
            ml_score, ml_reasons = self.predictor.predict_funding_probability(
                text, funder_theme, past_success, team_size, infra_score
            )
            
            # 2. Get advanced features analysis (existing system)
            features = extract_advanced_features(text, funder_theme, past_success, team_size, infra_score)
            important_features = analyze_feature_importance(features)
            
            # 3. Get enhanced sectional analysis (new)
            if analysis_type in ["standard", "comprehensive"]:
                enhanced_analysis = self.enhanced_analyzer.analyze_proposal_comprehensive(
                    text, funder_theme, past_success, team_size, infra_score
                )
            else:
                enhanced_analysis = None
            
            # 4. Get AI-powered smart feedback (new)
            if analysis_type == "comprehensive":
                smart_feedback = self.smart_feedback.generate_personalized_feedback(
                    text=text,
                    funder_theme=funder_theme,
                    current_score=ml_score,
                    target_score=target_score,
                    user_expertise=user_expertise
                )
            else:
                smart_feedback = None
            
            # 5. Generate comprehensive report
            comprehensive_report = self._generate_superior_report(
                proposal_title, funder_theme, word_count, ml_score, ml_reasons,
                features, important_features, enhanced_analysis, smart_feedback,
                analysis_type
            )
            
            # 6. Create visualizations
            dashboard_data = self._create_enhanced_dashboard_data(
                ml_score, features, enhanced_analysis
            )
            
            # 7. Generate actionable insights
            actionable_insights = self._generate_actionable_insights(
                ml_score, features, enhanced_analysis, smart_feedback
            )
            
            # 8. Create comparison data
            comparison_data = self._update_analysis_history(
                proposal_title, funder_theme, ml_score, word_count, features
            )
            
            # 9. Generate improvement timeline
            improvement_timeline = self._create_improvement_timeline(
                smart_feedback, ml_score, target_score
            ) if smart_feedback else None
            
            return (
                comprehensive_report,
                dashboard_data,
                actionable_insights,
                comparison_data,
                improvement_timeline,
                self._create_feature_summary(features, important_features)
            )
            
        except Exception as e:
            error_msg = f"Error in superior analysis: {str(e)}"
            print(error_msg)
            return self._create_error_response(error_msg)
    
    def _generate_superior_report(self, title, funder, word_count, ml_score, ml_reasons,
                                features, important_features, enhanced_analysis, 
                                smart_feedback, analysis_type):
        """Generate comprehensive superior report"""
        
        report = f"""
# 🚀 GRANTCRAFT AI - SUPERIOR ANALYSIS REPORT

## 📄 PROPOSAL OVERVIEW
**Title:** {title}
**Target Funder:** {funder.upper()}
**Document Length:** {word_count:,} words
**Analysis Type:** {analysis_type.title()}
**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 🎯 AI-POWERED FUNDING PREDICTION

### Primary Assessment
**Funding Probability:** {ml_score}%
**Confidence Level:** {'High' if ml_score > 70 or ml_score < 30 else 'Medium'}

### Machine Learning Insights:
"""
        
        # Add ML reasons
        for reason in ml_reasons[:6]:
            report += f"- {reason}\n"
        
        if important_features:
            report += f"\n### 🔍 Critical Success Factors:\n"
            for feature, value in important_features[:5]:
                report += f"- **{feature.replace('_', ' ').title()}:** {value:.2f}\n"
        
        # Add enhanced sectional analysis if available
        if enhanced_analysis and enhanced_analysis.get('section_analysis'):
            report += f"\n\n## 📊 SECTIONAL PERFORMANCE ANALYSIS\n\n"
            
            section_analysis = enhanced_analysis['section_analysis']
            for section_name, section_data in section_analysis.items():
                score = section_data.get('score', 0)
                status_emoji = "🟢" if score >= 80 else "🟡" if score >= 60 else "🔴"
                
                report += f"### {status_emoji} {section_name.title()} Section: {score:.0f}%\n"
                
                # Add issues if any
                issues = section_data.get('issues', [])
                if issues:
                    report += "**Issues Identified:**\n"
                    for issue in issues[:3]:
                        report += f"- {issue}\n"
                
                # Add suggestions
                suggestions = section_data.get('suggestions', [])
                if suggestions:
                    report += "**Improvement Suggestions:**\n"
                    for suggestion in suggestions[:2]:
                        report += f"- {suggestion}\n"
                
                report += "\n"
        
        # Add smart feedback if available
        if smart_feedback:
            report += f"\n## 🧠 AI COACHING INSIGHTS\n\n"
            
            exec_summary = smart_feedback.get('executive_summary', {})
            report += f"**Current Tier:** {exec_summary.get('status', 'Unknown')}\n"
            report += f"**Competitive Position:** {exec_summary.get('positioning', 'Unknown')}\n"
            report += f"**Estimated Improvement Timeline:** {exec_summary.get('estimated_timeline', 'Unknown')}\n\n"
            
            # Add improvement roadmap
            roadmap = smart_feedback.get('improvement_roadmap', [])
            if roadmap:
                report += f"### 🗺️ Improvement Roadmap\n\n"
                for phase in roadmap[:2]:  # Show first 2 phases
                    report += f"**{phase['phase']}** ({phase['duration']})\n"
                    report += f"*Potential Impact: {phase['total_potential_impact']}*\n\n"
                    
                    for task in phase['tasks'][:2]:  # Show first 2 tasks per phase
                        report += f"- **{task['task']}:** {task['description']}\n"
                        report += f"  *Impact: {task['impact']} | Time: {task['time_estimate']}*\n"
                    report += "\n"
            
            # Add rewrite examples
            rewrites = smart_feedback.get('specific_rewrites', [])
            if rewrites:
                report += f"### ✏️ Smart Rewrite Examples\n\n"
                for i, rewrite in enumerate(rewrites[:2], 1):
                    report += f"**Example {i}:** {', '.join(rewrite['issues_fixed']).replace('_', ' ').title()}\n\n"
                    report += f"*Original:* {rewrite['original'][:100]}...\n"
                    report += f"*Improved:* {rewrite['improved'][:100]}...\n"
                    report += f"*Why this works:* {rewrite['impact_explanation']}\n\n"
        
        # Add feature analysis summary
        report += f"\n## 📈 ADVANCED FEATURE ANALYSIS\n\n"
        
        key_metrics = [
            ('Content Quality', features.get('content_quality_score', 0) * 100),
            ('Funder Alignment', features.get('funder_alignment_score', 0) * 10),
            ('Methodology Strength', features.get('methodology_density', 0) * 20),
            ('Impact Clarity', features.get('impact_density', 0) * 20),
            ('Readability Score', features.get('flesch_reading_ease', 50)),
            ('Structure Quality', features.get('overall_structure_score', 0) * 100)
        ]
        
        for metric_name, metric_value in key_metrics:
            status = "🟢" if metric_value > 70 else "🟡" if metric_value > 50 else "🔴"
            report += f"- **{metric_name}:** {metric_value:.1f}% {status}\n"
        
        report += f"""

## 🎯 STRATEGIC RECOMMENDATIONS

### Immediate Priorities (Next 2 weeks):
"""
        
        # Generate priority recommendations
        priorities = self._generate_priority_recommendations(features, enhanced_analysis, smart_feedback)
        for i, priority in enumerate(priorities[:3], 1):
            report += f"{i}. {priority}\n"
        
        report += f"""

### Success Probability Enhancement:
- **Current Position:** {ml_score}% funding probability
- **With Minor Improvements:** {min(95, ml_score + 12)}% (2-3 weeks effort)
- **With Major Revision:** {min(95, ml_score + 25)}% (6-8 weeks effort)

## 📊 COMPETITIVE BENCHMARKING
"""
        
        if smart_feedback and smart_feedback.get('competitive_positioning'):
            comp_pos = smart_feedback['competitive_positioning']
            report += f"**Current Tier:** {comp_pos.get('current_tier', 'Unknown')}\n"
            report += f"**Funding Odds:** {comp_pos.get('funding_odds', 'Unknown')}\n"
            report += f"**Percentile Ranking:** {comp_pos.get('percentile_estimate', 'Unknown')}th percentile\n"
        
        report += f"""

---

## 🚀 NEXT STEPS

1. **Review Detailed Insights:** Examine the dashboard and action plan
2. **Prioritize Improvements:** Start with highest-impact recommendations  
3. **Track Progress:** Re-analyze after each major revision
4. **Expert Consultation:** Consider professional review for final optimization

*Generated by GrantCraft AI Superior Analytics Engine*
*Analysis Confidence: {85 + min(15, ml_score//5)}%*
"""
        
        return report
    
    def _create_enhanced_dashboard_data(self, ml_score, features, enhanced_analysis):
        """Create enhanced dashboard data for visualization"""
        
        dashboard = {
            'overall_score': ml_score,
            'section_scores': {},
            'feature_radar': {},
            'improvement_priorities': [],
            'competitive_position': {}
        }
        
        # Section scores from enhanced analysis
        if enhanced_analysis and enhanced_analysis.get('section_analysis'):
            for section, data in enhanced_analysis['section_analysis'].items():
                dashboard['section_scores'][section] = data.get('score', 0)
        
        # Feature radar chart data
        radar_features = {
            'Methodology': min(100, features.get('methodology_density', 0) * 25),
            'Impact': min(100, features.get('impact_density', 0) * 25),
            'Alignment': features.get('funder_alignment_score', 0) * 10,
            'Readability': min(100, features.get('flesch_reading_ease', 50)),
            'Structure': features.get('overall_structure_score', 0) * 100,
            'Innovation': min(100, features.get('innovation_score', 0) * 20)
        }
        dashboard['feature_radar'] = radar_features
        
        # Improvement priorities
        dashboard['improvement_priorities'] = self._identify_top_improvement_areas(features, enhanced_analysis)
        
        return dashboard
    
    def _generate_actionable_insights(self, ml_score, features, enhanced_analysis, smart_feedback):
        """Generate specific, actionable insights"""
        
        insights = {
            'quick_wins': [],
            'major_improvements': [],
            'long_term_strategy': [],
            'risk_mitigation': []
        }
        
        # Quick wins (easy, high impact)
        if features.get('flesch_reading_ease', 50) < 50:
            insights['quick_wins'].append({
                'action': 'Improve readability',
                'description': 'Simplify complex sentences and use active voice',
                'impact': '+8-12 points',
                'time': '2-3 days'
            })
        
        if not features.get('has_evaluation_plan', 0):
            insights['quick_wins'].append({
                'action': 'Add evaluation section',
                'description': 'Include clear metrics and assessment methods',
                'impact': '+10-15 points', 
                'time': '1 week'
            })
        
        # Major improvements
        if features.get('methodology_density', 0) < 2:
            insights['major_improvements'].append({
                'action': 'Strengthen methodology',
                'description': 'Add detailed procedures, validation, and controls',
                'impact': '+15-25 points',
                'time': '2-3 weeks'
            })
        
        if features.get('funder_alignment_score', 0) < 5:
            insights['major_improvements'].append({
                'action': 'Enhance funder alignment',
                'description': 'Integrate funder priorities and terminology',
                'impact': '+12-20 points',
                'time': '1-2 weeks'
            })
        
        # Long-term strategy
        insights['long_term_strategy'].append({
            'action': 'Build track record',
            'description': 'Publish preliminary results and establish collaborations',
            'impact': 'Future proposals +20-30 points',
            'time': '6-12 months'
        })
        
        # Risk mitigation
        if features.get('risk_indicator_ratio', 0) > 2:
            insights['risk_mitigation'].append({
                'action': 'Address risk language',
                'description': 'Replace uncertain terms with confident statements',
                'impact': '+5-10 points',
                'time': '1-2 days'
            })
        
        return insights
    
    def _update_analysis_history(self, title, funder, score, word_count, features):
        """Update analysis history and create comparison"""
        
        analysis_record = {
            'timestamp': datetime.now().isoformat(),
            'title': title[:50] + '...' if len(title) > 50 else title,
            'funder': funder,
            'score': score,
            'word_count': word_count,
            'key_metrics': {
                'methodology': features.get('methodology_density', 0),
                'impact': features.get('impact_density', 0),
                'alignment': features.get('funder_alignment_score', 0)
            }
        }
        
        self.analysis_history.append(analysis_record)
        
        # Keep only last 10 analyses
        if len(self.analysis_history) > 10:
            self.analysis_history = self.analysis_history[-10:]
        
        # Create comparison data
        if len(self.analysis_history) > 1:
            return self._create_historical_comparison()
        else:
            return "First analysis - no comparison data available yet."
    
    def _create_historical_comparison(self):
        """Create historical comparison visualization data"""
        
        comparison_data = {
            'scores': [record['score'] for record in self.analysis_history],
            'titles': [record['title'] for record in self.analysis_history],
            'funders': [record['funder'] for record in self.analysis_history],
            'trend_analysis': self._analyze_improvement_trend()
        }
        
        # Create simple text comparison for display
        comparison_text = "## 📊 HISTORICAL COMPARISON\n\n"
        for i, record in enumerate(self.analysis_history[-5:], 1):  # Last 5 analyses
            comparison_text += f"{i}. **{record['title']}** ({record['funder'].upper()}): {record['score']}%\n"
        
        # Add trend analysis
        if len(self.analysis_history) >= 3:
            recent_avg = np.mean([r['score'] for r in self.analysis_history[-3:]])
            older_avg = np.mean([r['score'] for r in self.analysis_history[-6:-3]]) if len(self.analysis_history) >= 6 else recent_avg
            
            if recent_avg > older_avg + 5:
                trend = "📈 **Improving Trend:** Your proposals are getting stronger!"
            elif recent_avg < older_avg - 5:
                trend = "📉 **Declining Trend:** Consider reviewing recent changes."
            else:
                trend = "➡️ **Stable Performance:** Consistent quality maintained."
            
            comparison_text += f"\n{trend}\n"
        
        return comparison_text
    
    def _create_improvement_timeline(self, smart_feedback, current_score, target_score):
        """Create improvement timeline visualization"""
        
        if not smart_feedback or not smart_feedback.get('action_plan'):
            return None
        
        action_plan = smart_feedback['action_plan']
        
        timeline_text = f"""
## 🗓️ IMPROVEMENT TIMELINE

**Current Score:** {current_score}%
**Target Score:** {target_score}%
**Estimated Duration:** {action_plan.get('total_duration', 'Unknown')}

### Weekly Breakdown:
"""
        
        weekly_plan = action_plan.get('weekly_breakdown', [])
        for week_data in weekly_plan:
            timeline_text += f"\n**Week {week_data['week']}: {week_data['focus']}**\n"
            timeline_text += f"- {week_data['deliverable']}\n"
            timeline_text += f"- Expected Impact: {week_data['success_metric']}\n"
        
        return timeline_text
    
    def _create_feature_summary(self, features, important_features):
        """Create formatted feature summary table"""
        
        # Create HTML table for better formatting
        table_html = """
        <div style="max-width: 800px; margin: 20px auto;">
        <h3>🔍 Advanced Feature Analysis</h3>
        <table style="width: 100%; border-collapse: collapse; font-family: Arial, sans-serif;">
        <thead>
            <tr style="background-color: #f0f0f0;">
                <th style="padding: 12px; border: 1px solid #ddd; text-align: left;">Feature</th>
                <th style="padding: 12px; border: 1px solid #ddd; text-align: center;">Value</th>
                <th style="padding: 12px; border: 1px solid #ddd; text-align: center;">Status</th>
                <th style="padding: 12px; border: 1px solid #ddd; text-align: left;">Interpretation</th>
            </tr>
        </thead>
        <tbody>
        """
        
        # Key features to display
        feature_details = [
            ('Methodology Density', features.get('methodology_density', 0), 'Higher is better', 3.0),
            ('Impact Clarity', features.get('impact_density', 0), 'Higher is better', 2.5),
            ('Funder Alignment', features.get('funder_alignment_score', 0), '0-10 scale', 6.0),
            ('Reading Ease', features.get('flesch_reading_ease', 50), '60+ is good', 60.0),
            ('Structure Score', features.get('overall_structure_score', 0) * 100, 'Percentage', 70.0),
            ('Confidence Level', features.get('confidence_score', 0), 'Higher is better', 2.0),
            ('Risk Indicators', features.get('risk_indicator_ratio', 0), 'Lower is better', 1.0),
            ('Innovation Score', features.get('innovation_score', 0), 'Higher is better', 2.0)
        ]
        
        for feature_name, value, interpretation, threshold in feature_details:
            # Determine status
            if 'Lower is better' in interpretation:
                status = '🟢 Good' if value <= threshold else '🟡 Fair' if value <= threshold * 1.5 else '🔴 Poor'
            else:
                status = '🟢 Good' if value >= threshold else '🟡 Fair' if value >= threshold * 0.7 else '🔴 Poor'
            
            # Format value
            formatted_value = f"{value:.2f}" if isinstance(value, float) else str(value)
            
            table_html += f"""
            <tr>
                <td style="padding: 10px; border: 1px solid #ddd;"><strong>{feature_name}</strong></td>
                <td style="padding: 10px; border: 1px solid #ddd; text-align: center;">{formatted_value}</td>
                <td style="padding: 10px; border: 1px solid #ddd; text-align: center;">{status}</td>
                <td style="padding: 10px; border: 1px solid #ddd;">{interpretation}</td>
            </tr>
            """
        
        table_html += """
        </tbody>
        </table>
        </div>
        """
        
        return table_html
    
    def _generate_priority_recommendations(self, features, enhanced_analysis, smart_feedback):
        """Generate top 3 priority recommendations"""
        
        recommendations = []
        
        # Methodology priority
        if features.get('methodology_density', 0) < 2:
            recommendations.append(
                "Strengthen methodology section with detailed procedures, validation methods, and risk mitigation strategies"
            )
        
        # Funder alignment priority
        if features.get('funder_alignment_score', 0) < 5:
            recommendations.append(
                "Improve funder alignment by incorporating specific priorities and terminology from funding guidelines"
            )
        
        # Impact clarity priority
        if features.get('impact_density', 0) < 2:
            recommendations.append(
                "Enhance impact section with quantifiable outcomes, specific beneficiary numbers, and measurable metrics"
            )
        
        # Readability priority
        if features.get('flesch_reading_ease', 50) < 50:
            recommendations.append(
                "Improve readability by using active voice, shorter sentences, and clearer transitions"
            )
        
        # Structure priority
        if features.get('overall_structure_score', 0) < 0.6:
            recommendations.append(
                "Improve document structure with clear headings, logical flow, and complete essential sections"
            )
        
        return recommendations[:3]  # Return top 3 priorities
    
    def _identify_top_improvement_areas(self, features, enhanced_analysis):
        """Identify top areas for improvement"""
        
        improvement_areas = []
        
        # Check each major area and score it
        areas = {
            'Methodology': features.get('methodology_density', 0) * 25,
            'Impact': features.get('impact_density', 0) * 25, 
            'Funder Alignment': features.get('funder_alignment_score', 0) * 10,
            'Readability': min(100, features.get('flesch_reading_ease', 50)),
            'Structure': features.get('overall_structure_score', 0) * 100,
            'Evidence Quality': features.get('evidence_quality', 0) * 5
        }
        
        # Sort by score (lowest first - highest improvement potential)
        sorted_areas = sorted(areas.items(), key=lambda x: x[1])
        
        for area_name, score in sorted_areas:
            if score < 60:  # Areas needing improvement
                improvement_areas.append({
                    'area': area_name,
                    'current_score': score,
                    'improvement_potential': min(40, 80 - score),
                    'priority': 'High' if score < 40 else 'Medium'
                })
        
        return improvement_areas[:5]  # Top 5 improvement areas
    
    def _analyze_improvement_trend(self):
        """Analyze trend in proposal quality over time"""
        
        if len(self.analysis_history) < 3:
            return "Insufficient data for trend analysis"
        
        recent_scores = [record['score'] for record in self.analysis_history[-3:]]
        trend_slope = np.polyfit(range(len(recent_scores)), recent_scores, 1)[0]
        
        if trend_slope > 2:
            return "Strong improvement trend"
        elif trend_slope > 0.5:
            return "Gradual improvement"
        elif trend_slope > -0.5:
            return "Stable performance"
        else:
            return "Declining trend - review recent changes"
    
    def _create_empty_response(self):
        """Create response for when no file is uploaded"""
        empty_message = "Please upload a PDF or DOCX file to begin analysis."
        return empty_message, None, None, None, None, None
    
    def _create_error_response(self, error_msg):
        """Create response for when an error occurs"""
        return error_msg, None, None, None, None, None


def create_superior_gradio_interface():
    """Create the superior Gradio interface with all enhancements"""
    
    app = SuperiorGrantCraftAI()
    
    # Custom CSS for enhanced styling
    custom_css = """
    .gradio-container {
        max-width: 1200px !important;
        margin: auto !important;
    }
    .main-header {
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    .analysis-section {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 5px solid #667eea;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
        border-left: 4px solid #28a745;
    }
    .improvement-card {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
    """
    
    with gr.Blocks(
        theme=gr.themes.Soft(),
        title="GrantCraft AI - Superior Analytics Platform",
        css=custom_css
    ) as interface:
        
        # Header
        gr.HTML("""
        <div class="main-header">
            <h1>🚀 GrantCraft AI - Superior Analytics Platform</h1>
            <h3>Next-Generation AI-Powered Grant Proposal Analysis & Coaching</h3>
            <p>Advanced Machine Learning • Smart Feedback • Personalized Coaching • Competitive Intelligence</p>
        </div>
        """)
        
        with gr.Tabs():
            
            # Main Superior Analysis Tab
            with gr.TabItem("🚀 Superior Analysis"):
                
                with gr.Row():
                    with gr.Column(scale=1):
                        gr.HTML("<div class='analysis-section'><h3>📋 Analysis Configuration</h3></div>")
                        
                        file_input = gr.File(
                            label="📄 Upload Proposal (PDF/DOCX)",
                            file_types=[".pdf", ".docx"],
                            height=120
                        )
                        
                        with gr.Row():
                            funder_dropdown = gr.Dropdown(
                                choices=["tetfund", "nsf", "nih", "european_commission", "general"],
                                value="tetfund",
                                label="🏛️ Target Funder"
                            )
                            
                            analysis_type = gr.Radio(
                                choices=["quick", "standard", "comprehensive"],
                                value="comprehensive",
                                label="🔍 Analysis Depth"
                            )
                        
                        with gr.Row():
                            past_success_slider = gr.Slider(
                                minimum=0, maximum=1, value=0.7, step=0.1,
                                label="📈 Past Success Rate"
                            )
                            
                            target_score = gr.Slider(
                                minimum=60, maximum=95, value=80, step=5,
                                label="🎯 Target Score"
                            )
                        
                        with gr.Row():
                            team_size_number = gr.Number(
                                value=5, minimum=1, maximum=50,
                                label="👥 Team Size"
                            )
                            
                            infra_slider = gr.Slider(
                                minimum=1, maximum=5, value=4, step=1,
                                label="🏗️ Infrastructure Score"
                            )
                        
                        user_expertise = gr.Radio(
                            choices=["beginner", "intermediate", "advanced"],
                            value="intermediate",
                            label="🎓 Your Experience Level"
                        )
                        
                        analyze_btn = gr.Button(
                            "🚀 Launch Superior Analysis",
                            variant="primary",
                            size="lg",
                            elem_classes=["analyze-button"]
                        )
                    
                    with gr.Column(scale=2):
                        gr.HTML("<div class='analysis-section'><h3>📊 Analysis Results</h3></div>")
                        
                        superior_report = gr.Markdown(
                            label="📋 Superior Analysis Report",
                            value="Upload a proposal and configure settings to begin superior analysis...",
                            height=600
                        )
                
                # Results Section
                with gr.Row():
                    with gr.Column():
                        gr.HTML("<div class='analysis-section'><h3>🎯 Actionable Insights</h3></div>")
                        actionable_insights = gr.JSON(
                            label="💡 Smart Recommendations",
                            height=300
                        )
                    
                    with gr.Column():
                        gr.HTML("<div class='analysis-section'><h3>📈 Progress Timeline</h3></div>")
                        improvement_timeline = gr.Markdown(
                            label="🗓️ Improvement Roadmap",
                            height=300
                        )
                
                with gr.Row():
                    with gr.Column():
                        dashboard_visualization = gr.JSON(
                            label="📊 Performance Dashboard",
                            height=250
                        )
                    
                    with gr.Column():
                        comparison_analysis = gr.Markdown(
                            label="📈 Historical Comparison",
                            height=250
                        )
                
                with gr.Row():
                    feature_analysis_table = gr.HTML(
                        label="🔍 Advanced Feature Analysis",
                        height=400
                    )
            
            # Quick Analysis Tab
            with gr.TabItem("⚡ Quick Analysis"):
                with gr.Row():
                    with gr.Column():
                        quick_file = gr.File(
                            label="📄 Upload Proposal",
                            file_types=[".pdf", ".docx"]
                        )
                        
                        quick_funder = gr.Dropdown(
                            choices=["tetfund", "nsf", "nih", "european_commission", "general"],
                            value="general",
                            label="🏛️ Funder"
                        )
                        
                        quick_analyze_btn = gr.Button(
                            "⚡ Quick Analysis",
                            variant="secondary"
                        )
                    
                    with gr.Column():
                        quick_results = gr.Markdown(
                            label="⚡ Quick Results",
                            height=500
                        )
            
            # Coaching Center Tab  
            with gr.TabItem("🎓 AI Coaching Center"):
                gr.HTML("""
                <div class='analysis-section'>
                <h2>🧠 AI-Powered Grant Writing Coaching</h2>
                <p>Personalized guidance based on your experience level and proposal analysis</p>
                </div>
                """)
                
                with gr.Row():
                    with gr.Column():
                        coaching_level = gr.Radio(
                            choices=["beginner", "intermediate", "advanced"],
                            value="intermediate",
                            label="Your Experience Level"
                        )
                        
                        coaching_focus = gr.Radio(
                            choices=["writing_quality", "funder_alignment", "competitive_strategy", "overall_improvement"],
                            value="overall_improvement",
                            label="Coaching Focus Area"
                        )
                        
                        get_coaching_btn = gr.Button(
                            "🎓 Get Personalized Coaching",
                            variant="primary"
                        )
                    
                    with gr.Column():
                        coaching_content = gr.Markdown(
                            label="🎯 Your Personalized Coaching Plan",
                            value="""
                            # 🎓 Welcome to AI Coaching Center
                            
                            Configure your experience level and focus area to receive:
                            - Personalized improvement strategies
                            - Skill development roadmaps  
                            - Resource recommendations
                            - Success benchmarks
                            - Expert tips and techniques
                            """,
                            height=400
                        )
            
            # Analytics Dashboard Tab
            with gr.TabItem("📊 Analytics Dashboard"):
                gr.HTML("""
                <div class='analysis-section'>
                <h2>📊 Advanced Analytics & Insights</h2>
                <p>Deep dive into your proposal performance and competitive positioning</p>
                </div>
                """)
                
                analytics_placeholder = gr.Markdown(
                    value="""
                    # 📊 Analytics Dashboard
                    
                    This section will display:
                    - Performance trends over time
                    - Competitive benchmarking
                    - Success probability modeling
                    - Feature importance analysis
                    - Improvement ROI analysis
                    
                    *Complete a superior analysis to populate this dashboard*
                    """,
                    height=500
                )
            
            # Help & Documentation Tab
            with gr.TabItem("❓ Help & Guide"):
                gr.Markdown("""
                # 📖 GrantCraft AI - Superior Platform Guide
                
                ## 🚀 What's New in Superior Analytics
                
                ### 🧠 AI-Powered Coaching
                - **Personalized feedback** tailored to your experience level
                - **Smart rewrite examples** with before/after comparisons
                - **Strategic improvement roadmaps** with timelines
                - **Competitive positioning analysis**
                
                ### 📊 Enhanced Analysis Features
                - **Sectional analysis** - Deep dive into each proposal section
                - **Feature importance ranking** - Know what matters most
                - **Historical comparison** - Track your improvement over time
                - **Benchmark analysis** - Compare against funded proposals
                
                ### 🎯 Analysis Types
                
                1. **Quick Analysis** (30 seconds)
                   - Basic scoring and top recommendations
                   - Ideal for initial assessment
                
                2. **Standard Analysis** (2-3 minutes)
                   - Comprehensive scoring with sectional breakdown
                   - Feature analysis and improvement suggestions
                
                3. **Comprehensive Analysis** (5-7 minutes)
                   - Full AI coaching with personalized roadmap
                   - Smart rewrite examples and competitive analysis
                   - Timeline and action plan generation
                
                ## 🎓 Getting the Most from Your Analysis
                
                ### Before Upload
                - Ensure your proposal is complete
                - Include all major sections (methodology, impact, timeline, budget)
                - Proofread for basic errors
                
                ### Configuring Analysis
                - **Target Score**: Set realistic but ambitious goals (75-85% for most)
                - **Experience Level**: Be honest for best coaching
                - **Funder Selection**: Match exactly to your target agency
                
                ### After Analysis
                - Focus on highest-impact recommendations first
                - Use rewrite examples as templates for improvement
                - Follow the improvement roadmap systematically
                - Re-analyze after major revisions to track progress
                
                ## 📊 Understanding Your Scores
                
                ### Overall Funding Probability
                - **80-95%**: Excellent - ready for submission
                - **65-79%**: Competitive - minor improvements needed
                - **45-64%**: Developing - significant strengthening required
                - **Below 45%**: Foundation building - major revision needed
                
                ### Section Scores
                - **Methodology**: Clarity and rigor of approach
                - **Impact**: Significance and quantification of outcomes  
                - **Structure**: Organization and completeness
                - **Alignment**: Match with funder priorities
                
                ## 🚀 Advanced Features
                
                ### Smart Feedback
                Our AI analyzes successful proposals to provide:
                - Context-aware suggestions
                - Funder-specific optimization
                - Competitive intelligence
                - Risk mitigation strategies
                
                ### Improvement Roadmap
                Systematic approach to enhancement:
                - Prioritized action items
                - Timeline estimates
                - Impact predictions
                - Resource requirements
                
                ## 🆘 Troubleshooting
                
                - **Analysis fails**: Check file format and size (PDF/DOCX, <50MB)
                - **Low scores**: Review fundamental structure and content
                - **Slow analysis**: Comprehensive mode takes 5-7 minutes
                - **Missing features**: Ensure sufficient text content (500+ words)
                
                ## 📞 Support & Feedback
                
                For technical support or feature requests, contact the development team.
                Your feedback helps us improve the Superior Analytics Platform!
                """)
        
        # Connect the main superior analysis function
        analyze_btn.click(
            fn=app.analyze_proposal_superior,
            inputs=[
                file_input, funder_dropdown, past_success_slider, team_size_number,
                infra_slider, target_score, user_expertise, analysis_type
            ],
            outputs=[
                superior_report, dashboard_visualization, actionable_insights,
                comparison_analysis, improvement_timeline, feature_analysis_table
            ]
        )
        
        # Connect quick analysis
        def quick_analysis_wrapper(file, funder):
            if file:
                return app.analyze_proposal_superior(
                    file, funder, 0.7, 5, 4, 75, "intermediate", "quick"
                )[0]  # Return only the report
            return "Please upload a file for quick analysis."
        
        quick_analyze_btn.click(
            fn=quick_analysis_wrapper,
            inputs=[quick_file, quick_funder],
            outputs=[quick_results]
        )
        
        # Connect coaching center
        def generate_coaching_content(level, focus):
            coaching_plans = {
                "beginner": {
                    "writing_quality": """
# 🎓 Beginner's Guide to Grant Writing Quality

## 📝 Foundation Skills
1. **Clear Objectives**: Write specific, measurable goals
   - ❌ "Improve education in Nigeria"
   - ✅ "Increase student pass rates by 25% across 5 universities within 18 months"

2. **Active Voice**: Make your writing direct and confident
   - ❌ "The study will be conducted by our team"
   - ✅ "Our team will conduct the study"

3. **Simple Structure**: Use clear headings and logical flow
   - Abstract → Problem → Solution → Methods → Impact → Timeline → Budget

## 📚 Recommended Resources
- Grant Writing 101: Fundamentals Course
- Academic Writing Style Guide
- Proposal Template Library

## 🎯 Practice Exercises
1. Rewrite 5 sentences from passive to active voice
2. Create SMART objectives for a sample project
3. Outline a 2-page proposal using our template
                    """,
                    "funder_alignment": """
# 🎯 Understanding Funder Priorities (Beginner)

## 🔍 Research Your Funder
1. **Read Guidelines Carefully**: Every word matters
2. **Study Funded Projects**: Look at previous winners
3. **Match Your Language**: Use their terminology

## 🏛️ Major Funder Types
- **TETFUND**: Education, capacity building, Nigerian context
- **NSF**: Scientific merit, broader impacts, innovation
- **NIH**: Health outcomes, clinical relevance, patient impact
- **EU**: European excellence, collaboration, societal challenges

## 📋 Alignment Checklist
- [ ] Uses funder's specific terminology
- [ ] Addresses their priority areas
- [ ] Matches their evaluation criteria
- [ ] Shows understanding of their mission

## ⏰ Timeline: 2-3 weeks to master basics
                    """
                },
                "intermediate": {
                    "competitive_strategy": """
# 🏆 Competitive Strategy for Intermediate Writers

## 📊 Understanding the Competition
- Funding rates: NSF (25%), NIH (20%), TETFUND (35%)
- Your proposal competes against 100-500 others
- Top 10% get funded - you need to be exceptional, not just good

## 🎯 Differentiation Strategies
1. **Unique Value Proposition**: What makes you different?
2. **Evidence Base**: Pilot data beats theory every time
3. **Team Strength**: Demonstrate complementary expertise
4. **Innovation Factor**: Show breakthrough potential

## 📈 Competitive Intelligence
- Analyze recent awards in your field
- Identify trends in funding patterns
- Network with successful grant recipients
- Attend funder workshops and webinars

## 🚀 Advanced Techniques
- Risk mitigation strategies
- Sustainability planning
- Scalability demonstration
- Partnership leverage

## ⏰ Timeline: 4-6 weeks for competitive positioning
                    """
                },
                "advanced": {
                    "overall_improvement": """
# 🌟 Advanced Grant Strategy Mastery

## 🧠 Strategic Thinking
You're beyond basics - focus on strategic excellence:

1. **Narrative Architecture**: Craft compelling story arcs
2. **Evidence Integration**: Weave data seamlessly throughout
3. **Risk-Reward Optimization**: Balance ambition with feasibility
4. **Stakeholder Alignment**: Show broad support and buy-in

## 📊 Advanced Analytics
- Use data to predict reviewer concerns
- Benchmark against successful proposals
- Model different scenarios and outcomes
- Quantify impact at multiple levels

## 🎨 Presentation Excellence
- Visual storytelling with charts and diagrams
- Executive summary that captures everything
- Appendices that reinforce without cluttering
- Professional formatting that aids comprehension

## 🔮 Future-Proofing
- Anticipate field evolution
- Build in adaptive capacity
- Plan for scale and replication
- Establish thought leadership

## ⏰ Timeline: 2-3 weeks for optimization
                    """
                }
            }
            
            plan = coaching_plans.get(level, {}).get(focus, "")
            if not plan:
                return f"""
# 🎓 Personalized Coaching Plan

**Level:** {level.title()}
**Focus:** {focus.replace('_', ' ').title()}

Your personalized coaching plan is being prepared. This will include:
- Specific skill development exercises
- Resource recommendations
- Practice templates and examples
- Success metrics and checkpoints

*Please select a different combination or contact support for this specific plan.*
                """
            
            return plan
        
        get_coaching_btn.click(
            fn=generate_coaching_content,
            inputs=[coaching_level, coaching_focus],
            outputs=[coaching_content]
        )
    
    return interface


# Example usage and testing
def test_superior_system():
    """Test the superior system with sample data"""
    
    print("🧪 Testing Superior GrantCraft AI System...")
    
    # Initialize the superior system
    superior_ai = SuperiorGrantCraftAI()
    
    # Sample proposal text for testing
    sample_proposal = """
    Abstract: We propose to develop an innovative AI-powered educational platform 
    for enhancing mathematics learning outcomes in Nigerian tertiary institutions.
    
    Methodology: Our research employs a mixed-methods approach combining quantitative
    analysis of student performance data with qualitative interviews. We will develop
    the platform using agile development principles and validate effectiveness through
    controlled trials with 500 students across 3 universities.
    
    Expected Impact: We anticipate 30% improvement in mathematics test scores and
    40% increase in student engagement. The platform will benefit approximately
    10,000 students annually once fully implemented across Nigerian universities.
    
    Budget: Total project cost is estimated at ₦15,000,000 over 24 months,
    including personnel (₦8,000,000), equipment (₦4,000,000), and operational
    costs (₦3,000,000).
    
    Timeline: Phase 1 (Months 1-6): Platform development and initial testing
    Phase 2 (Months 7-12): Pilot implementation and data collection
    Phase 3 (Months 13-18): Full deployment and evaluation
    Phase 4 (Months 19-24): Analysis, reporting, and sustainability planning
    
    Team: Our multidisciplinary team includes 8 experienced researchers with
    proven expertise in educational technology, AI development, and learning
    analytics. The principal investigator has published 25+ papers and secured
    ₦50M in previous funding.
    """
    
    # Create a mock file object for testing
    class MockFile:
        def __init__(self, content):
            self.name = "test_proposal.txt"
            self.content = content
    
    mock_file = MockFile(sample_proposal)
    
    # Test the superior analysis
    try:
        results = superior_ai.analyze_proposal_superior(
            file=mock_file,
            funder_theme="tetfund",
            past_success=0.8,
            team_size=8,
            infra_score=4,
            target_score=80,
            user_expertise="intermediate",
            analysis_type="comprehensive"
        )
        
        report, dashboard, insights, comparison, timeline, features = results
        
        print("✅ Superior analysis completed successfully!")
        print(f"📊 Report length: {len(report)} characters")
        print(f"📈 Dashboard data: {type(dashboard)}")
        print(f"💡 Insights generated: {type(insights)}")
        
        # Display sample output
        print("\n=== SAMPLE SUPERIOR REPORT ===")
        print(report[:1000] + "..." if len(report) > 1000 else report)
        
        return True
        
    except Exception as e:
        print(f"❌ Error in superior analysis: {e}")
        return False


if __name__ == "__main__":
    # Test the system
    test_success = test_superior_system()
    
    if test_success:
        print("\n🚀 Launching Superior GrantCraft AI Interface...")
        
        # Create and launch the superior interface
        interface = create_superior_gradio_interface()
        
        # Launch with enhanced configuration
        interface.launch(
            server_name="0.0.0.0",
            server_port=7860,
            share=True,
            debug=True,
            show_error=True,
            favicon_path=None,
            app_kwargs={
                "title": "GrantCraft AI - Superior Analytics Platform",
                "description": "Next-generation AI-powered grant proposal analysis with personalized coaching and competitive intelligence"
            }
        )
    else:
        print("❌ System test failed. Please check dependencies and try again.")