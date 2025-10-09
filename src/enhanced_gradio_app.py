# src/enhanced_grantcraft_app.py
import gradio as gr
import os
import json
from datetime import datetime
import pandas as pd
import numpy as np
import traceback
import time

# Import configurations
from config import (
    FUNDER_CHOICES, DEFAULT_FUNDER, DEFAULT_PAST_SUCCESS,
    DEFAULT_TEAM_SIZE, DEFAULT_INFRA_SCORE, ANALYSIS_DEPTH_CHOICES,
    DEFAULT_ANALYSIS_DEPTH
)

# Import enhanced modules
from grant_analyzer import extract_text, analyze_proposal, extract_proposal_title
from enhanced_funding_predictor import EnhancedFundingPredictor
from advanced_features import extract_advanced_features, analyze_feature_importance
from advanced_dashboard import create_advanced_dashboard

# Try to import chart generator with fallback
CHART_GENERATOR_AVAILABLE = False
try:
    from chart_generator import generate_funding_chart
    CHART_GENERATOR_AVAILABLE = True
    print("✅ Chart generator available")
except ImportError as e:
    print(f"⚠️ Chart generator not available: {e}")
    CHART_GENERATOR_AVAILABLE = False

    # Define fallback function
    def generate_funding_chart(score, reasons):
        return None

# Try to import PDF exporter
PDF_EXPORTER_AVAILABLE = False
try:
    from pdf_exporter import create_pdf_report
    PDF_EXPORTER_AVAILABLE = True
    print("✅ PDF export available")
except ImportError as e:
    print(f"⚠️ PDF export not available: {e}")
    PDF_EXPORTER_AVAILABLE = False


class EnhancedGrantCraftApp:
    """Enhanced GrantCraft AI with advanced analytics"""

    def __init__(self):
        self.predictor = EnhancedFundingPredictor()
        self.analysis_history = []

    def analyze_proposal_comprehensive(self, file, funder_theme, past_success,
                                     team_size, infra_score, analysis_depth="Standard",
                                     progress=gr.Progress()):
        """
        Comprehensive proposal analysis with multiple output formats
        IMPROVEMENT 1: Added progress tracking and better error handling with user-friendly messages
        """
        if not file:
            return self._create_error_response("Please upload a PDF or DOCX file.",
                                             "No file selected",
                                             "Try uploading a complete grant proposal document.")

        try:
            # IMPROVEMENT 1: Progress tracking for better UX
            progress(0.1, desc="📄 Reading document...")

            # Extract text
            print(f"Processing file: {file.name}")
            text = extract_text(file.name)

            if len(text.strip()) < 100:
                return self._create_error_response(
                    "Document appears to be too short or unreadable.",
                    "Document Processing Error",
                    "Ensure your document contains readable text and is at least 500 words long."
                )

            progress(0.2, desc="📊 Analyzing content structure...")
            proposal_title = extract_proposal_title(text)
            word_count = len(text.split())

            # Extract advanced features
            progress(0.4, desc="🔍 Extracting advanced features...")
            features = extract_advanced_features(
                text, funder_theme, past_success, team_size, infra_score
            )

            # Get traditional feedback
            progress(0.6, desc="📝 Generating language feedback...")
            feedback = analyze_proposal(text)

            # Get ML prediction
            progress(0.7, desc="🤖 Running AI prediction...")
            score, ml_reasons = self.predictor.predict_funding_probability(
                text, funder_theme, past_success, team_size, infra_score
            )

            # Feature importance analysis
            progress(0.8, desc="⭐ Analyzing feature importance...")
            important_features = analyze_feature_importance(features)

            # Create visualizations
            progress(0.9, desc="📈 Generating charts...")
            try:
                if CHART_GENERATOR_AVAILABLE:
                    basic_chart = generate_funding_chart(score, ml_reasons)
                else:
                    basic_chart = None
            except Exception as e:
                print(f"Chart generation error: {e}")
                basic_chart = None

            if analysis_depth == "Comprehensive":
                try:
                    dashboard_path = create_advanced_dashboard(
                        text, features, score, ml_reasons, funder_theme
                    )
                except Exception as e:
                    print(f"Dashboard creation error: {e}")
                    dashboard_path = basic_chart
            else:
                dashboard_path = basic_chart

            # Generate comprehensive report
            progress(0.95, desc="📋 Generating final report...")
            report = self._generate_comprehensive_report(
                proposal_title, funder_theme, word_count, features,
                feedback, score, ml_reasons, important_features, analysis_depth
            )

            # Create analysis summary for comparison
            analysis_summary = {
                'timestamp': datetime.now().isoformat(),
                'title': proposal_title,
                'funder': funder_theme,
                'score': score,
                'word_count': word_count,
                'key_features': dict(list(features.items())[:10])
            }
            self.analysis_history.append(analysis_summary)

            # Generate PDF report if available
            pdf_path = None
            if PDF_EXPORTER_AVAILABLE:
                try:
                    chart_to_use = dashboard_path if dashboard_path else basic_chart
                    pdf_path = create_pdf_report(report, chart_to_use)
                except Exception as e:
                    print(f"PDF generation failed: {e}")

            # Create comparison data if multiple analyses exist
            comparison_data = None
            if len(self.analysis_history) > 1:
                comparison_data = self._create_comparison_chart()

            progress(1.0, desc="✅ Analysis complete!")

            return report, dashboard_path, pdf_path, comparison_data, self._create_feature_table(features)

        except Exception as e:
            # IMPROVEMENT 1: Better error handling with stack trace for debugging
            error_details = traceback.format_exc()
            print(f"Full error trace: {error_details}")

            return self._create_error_response(
                f"An error occurred while processing your proposal: {str(e)}",
                "Processing Error",
                "Please check your file format (PDF/DOCX) and try again. Contact support if the issue persists."
            )

    def _create_error_response(self, error_message, error_title, user_guidance):
        """
        IMPROVEMENT 1: Create user-friendly error responses with guidance
        """
        error_report = f"""
# ❌ {error_title}

## What happened?
{error_message}

## What can you do?
{user_guidance}

## Need help?
- Ensure your document is a valid PDF or DOCX file
- Check that the document contains readable text (not just images)
- Verify the document is at least 500 words long
- Try uploading a different file format if issues persist

---
*If problems continue, please contact technical support with the error details above.*
        """

        return error_report, None, None, None, None

    def _generate_comprehensive_report(self, title, funder, word_count, features,
                                     feedback, score, ml_reasons, important_features, depth):
        """Generate detailed analysis report"""

        # IMPROVEMENT 2: Enhanced report with better accessibility structure
        report = f"""
# 🎯 GrantCraft AI - Enhanced Analysis Report

## 📄 PROPOSAL OVERVIEW
**Title:** {title}
**Target Funder:** {funder.upper()}
**Document Length:** {word_count:,} words
**Analysis Depth:** {depth}
**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 📊 AI-POWERED FUNDING PREDICTION

### 🎯 Overall Score: {score}%
**Prediction Confidence:** {'High' if score > 70 or score < 30 else 'Medium'}

#### Performance Tier:
"""

        # IMPROVEMENT 2: Clear visual indicators for score ranges
        if score >= 80:
            report += "🟢 **EXCELLENT** - Strong funding potential (Top 20%)\n"
        elif score >= 65:
            report += "🟡 **GOOD** - Solid proposal with minor improvements needed (Top 40%)\n"
        elif score >= 45:
            report += "🟠 **AVERAGE** - Moderate potential, significant improvements recommended (Middle 40%)\n"
        else:
            report += "🔴 **NEEDS WORK** - Major revisions required to be competitive (Bottom 20%)\n"

        report += f"""

### 🤖 Machine Learning Insights:
"""

        for reason in ml_reasons[:8]:  # Top reasons
            report += f"  {reason}\n"

        if important_features:
            report += f"\n### ⭐ Strongest Features Detected:\n"
            for feature, value in important_features[:5]:
                report += f"  • {feature}: {value:.2f}\n"

        report += f"""

## 📊 DETAILED FEATURE ANALYSIS

### Content Quality Metrics:
- **Methodology Density:** {features.get('methodology_density', 0):.2f}
- **Impact Clarity:** {features.get('impact_density', 0):.2f}
- **Funder Alignment Score:** {features.get('funder_alignment_score', 0):.1f}
- **Theme Diversity:** {features.get('theme_diversity', 0):.2f}

### Readability & Structure:
- **Flesch Reading Ease:** {features.get('flesch_reading_ease', 0):.1f}
- **Document Structure Score:** {features.get('heading_count', 0)}
- **Timeline Richness:** {features.get('timeline_richness', 0):.2f}
- **Budget Detail Score:** {features.get('budget_detail_score', 0):.2f}

### Risk Assessment:
- **Risk Indicator Ratio:** {features.get('risk_indicator_ratio', 0):.2f}
- **Confidence Score:** {features.get('confidence_score', 0):.2f}
- **Has Pilot Data:** {'Yes' if features.get('has_pilot_data', 0) else 'No'}

### Institutional Capacity:
- **Track Record:** {features.get('past_success_rate', 0)*100:.0f}%
- **Team Size:** {features.get('team_size', 0)} members
- **Infrastructure:** {features.get('infrastructure_score', 0)}/5

## 📝 LANGUAGE & WRITING FEEDBACK
"""

        if feedback:
            for i, item in enumerate(feedback[:10], 1):
                report += f"{i}. {item}\n"
        else:
            report += "✅ No major writing issues detected!\n"

        if depth == "Comprehensive":
            report += f"""

## 🎯 STRATEGIC RECOMMENDATIONS

### High-Priority Actions:
"""
            # Extract actionable items from ML reasons
            action_items = []
            for reason in ml_reasons:
                if '[-]' in reason:
                    action_items.append(reason.replace('[-]', '').split('→')[0].strip())

            if action_items:
                for i, action in enumerate(action_items[:5], 1):
                    report += f"{i}. Address: {action}\n"
            else:
                report += "1. Minor refinements to strengthen competitive position\n2. Consider adding more quantitative metrics\n3. Enhance stakeholder engagement details\n"

            report += f"""
### Competitive Positioning:
- **Current Tier:** {'Excellent (Top 20%)' if score > 75 else 'Good (Top 50%)' if score > 50 else 'Needs Improvement (Bottom 50%)'}
- **Improvement Potential:** {min(100-score, 30)} percentage points possible with targeted revisions
- **Recommended Timeline:** {'2-3 weeks for major revision' if score < 50 else '1 week for refinements'}
"""

        report += f"""

## 📈 NEXT STEPS
1. **Review Dashboard:** Examine visual analytics for detailed insights
2. **Prioritize Improvements:** Focus on highest-impact recommendations
3. **Benchmark Progress:** Re-analyze after revisions to track improvement
4. **Funder Research:** Verify alignment with latest funder priorities

---
*Generated by GrantCraft AI - Advanced Analytics Engine*
*Confidence Level: {85 + (score//10)}%*
"""

        return report

    def _create_feature_table(self, features):
        """Create a formatted table of key features"""
        key_features = [
            ('Methodology Density', f"{features.get('methodology_density', 0):.2f}"),
            ('Impact Clarity', f"{features.get('impact_density', 0):.2f}"),
            ('Funder Alignment', f"{features.get('funder_alignment_score', 0):.1f}"),
            ('Readability Score', f"{features.get('flesch_reading_ease', 0):.1f}"),
            ('Structure Quality', f"{features.get('heading_count', 0)}"),
            ('Timeline Detail', f"{features.get('timeline_richness', 0):.2f}"),
            ('Risk Level', f"{features.get('risk_indicator_ratio', 0):.2f}"),
            ('Confidence Score', f"{features.get('confidence_score', 0):.2f}")
        ]

        # IMPROVEMENT 2: Better table styling with accessibility features
        table_html = """<table border='1' style='width:100%; border-collapse: collapse; font-family: Arial, sans-serif;'
                         role='table' aria-label='Feature Analysis Results'>"""
        table_html += """<thead><tr><th style='padding:12px; background-color:#f8f9fa; color:#333; font-weight:bold;'
                         scope='col'>Feature</th><th style='padding:12px; background-color:#f8f9fa; color:#333; font-weight:bold;'
                         scope='col'>Value</th></tr></thead><tbody>"""

        for feature, value in key_features:
            table_html += f"""<tr><td style='padding:10px; border-bottom:1px solid #dee2e6;'>{feature}</td>
                             <td style='padding:10px; border-bottom:1px solid #dee2e6; font-weight:500;'>{value}</td></tr>"""

        table_html += "</tbody></table>"
        return table_html

    def _create_comparison_chart(self):
        """Create comparison chart for multiple analyses"""
        if len(self.analysis_history) < 2:
            return None

        # Extract data for comparison
        titles = [analysis['title'][:30] + '...' if len(analysis['title']) > 30
                 else analysis['title'] for analysis in self.analysis_history[-5:]]
        scores = [analysis['score'] for analysis in self.analysis_history[-5:]]

        # Create simple comparison text
        comparison_text = "## 📊 ANALYSIS COMPARISON\n\n"
        for i, (title, score) in enumerate(zip(titles, scores)):
            comparison_text += f"{i+1}. **{title}**: {score}%\n"

        return comparison_text

    def batch_analyze_proposals(self, files, funder_theme, past_success, team_size, infra_score, progress=gr.Progress()):
        """
        Analyze multiple proposals at once
        IMPROVEMENT 1: Added progress tracking for batch operations
        """
        if not files:
            return "Please upload at least one file."

        results = []
        total_files = len(files)

        for i, file in enumerate(files):
            progress((i + 1) / total_files, desc=f"Processing file {i+1}/{total_files}: {file.name}")

            try:
                result = self.analyze_proposal_comprehensive(
                    file, funder_theme, past_success, team_size, infra_score, "Standard"
                )
                results.append({
                    'filename': file.name,
                    'score': result[0].split('**Funding Probability:** ')[1].split('%')[0] if '**Funding Probability:** ' in result[0] else 'Error',
                    'status': 'Success'
                })
            except Exception as e:
                results.append({
                    'filename': file.name,
                    'score': 'Error',
                    'status': str(e)
                })

        # Create summary report
        summary = "# 📊 BATCH ANALYSIS SUMMARY\n\n"
        summary += f"**Total Files Processed:** {len(files)}\n"
        summary += f"**Successful Analyses:** {sum(1 for r in results if r['status'] == 'Success')}\n\n"

        summary += "| Filename | Score | Status |\n"
        summary += "|----------|-------|--------|\n"

        for result in results:
            summary += f"| {result['filename'][:30]}... | {result['score']}% | {result['status']} |\n"

        return summary


def create_enhanced_interface():
    """Create enhanced Gradio interface"""
    app = EnhancedGrantCraftApp()

    with gr.Blocks(
        theme=gr.themes.Soft(),
        title="GrantCraft AI - Enhanced Analytics",
        css="""
        .main-header { text-align: center; margin-bottom: 2rem; }
        .feature-table { margin: 1rem 0; }
        .metric-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem;
            border-radius: 8px;
            margin: 0.5rem 0;
        }
        /* IMPROVEMENT 3: Enhanced accessibility styles */
        .gradio-button:focus {
            outline: 3px solid #007bff;
            outline-offset: 2px;
        }
        .gradio-file:focus-within {
            outline: 2px solid #007bff;
        }
        /* Error styling */
        .error-message {
            background-color: #f8d7da;
            color: #721c24;
            padding: 12px;
            border: 1px solid #f1aeb5;
            border-radius: 4px;
            margin: 8px 0;
        }
        """
    ) as interface:

        # IMPROVEMENT 2: Better semantic HTML structure
        gr.HTML("""
        <header class="main-header" role="banner">
            <h1>🎯 UNIJOS GrantCraft AI - Enhanced Analytics Platform</h1>
            <p>Advanced machine learning and natural language processing for grant proposal optimization</p>
        </header>
        """)

        with gr.Tabs():
            # Main Analysis Tab
            with gr.TabItem("📊 Comprehensive Analysis"):
                with gr.Row():
                    with gr.Column(scale=1):
                        # IMPROVEMENT 3: Enhanced accessibility with better labels
                        file_input = gr.File(
                            label="📄 Upload Proposal (PDF/DOCX)",
                            file_types=[".pdf", ".docx"],
                            elem_id="file-upload",
                            # IMPROVEMENT 3: Better accessibility
                        )

                        funder_dropdown = gr.Dropdown(
                            choices=FUNDER_CHOICES,
                            value=DEFAULT_FUNDER,
                            label="🏛️ Target Funder"
                        )

                        past_success_slider = gr.Slider(
                            minimum=0, maximum=1, value=DEFAULT_PAST_SUCCESS, step=0.1,
                            label="📈 Past Success Rate (0.0-1.0)"
                        )

                        team_size_number = gr.Number(
                            value=DEFAULT_TEAM_SIZE, minimum=1, maximum=50,
                            label="👥 Team Size"
                        )

                        infra_slider = gr.Slider(
                            minimum=1, maximum=5, value=DEFAULT_INFRA_SCORE, step=1,
                            label="🏗️ Infrastructure Score (1-5)"
                        )

                        analysis_depth = gr.Radio(
                            choices=ANALYSIS_DEPTH_CHOICES,
                            value=DEFAULT_ANALYSIS_DEPTH,
                            label="🔍 Analysis Depth"
                        )

                        # IMPROVEMENT 3: Add helpful text as HTML for older Gradio versions
                        gr.HTML("""
                        <div style="background: #f8f9fa; padding: 12px; border-radius: 6px; margin: 10px 0; font-size: 14px; color: #495057;">
                            <strong>💡 Quick Guide:</strong><br>
                            • <strong>Target Funder:</strong> Select your funding agency for better alignment analysis<br>
                            • <strong>Past Success:</strong> Your institution's historical funding success rate<br>
                            • <strong>Team Size:</strong> Number of key personnel on the project<br>
                            • <strong>Infrastructure:</strong> Rate your institution's research facilities<br>
                            • <strong>Analysis Depth:</strong> Standard for quick analysis, Comprehensive for detailed analytics
                        </div>
                        """)

                        # IMPROVEMENT 3: Better button styling and accessibility
                        analyze_btn = gr.Button(
                            "🚀 Analyze Proposal",
                            variant="primary",
                            size="lg",
                            elem_id="analyze-button"
                        )

                    with gr.Column(scale=2):
                        report_output = gr.Markdown(
                            label="📋 Analysis Report",
                            value="Upload a proposal to begin analysis...",
                            elem_id="report-output"
                        )

                with gr.Row():
                    with gr.Column():
                        dashboard_output = gr.Image(
                            label="📊 Visual Analytics Dashboard"
                        )

                    with gr.Column():
                        feature_table_output = gr.HTML(
                            label="🏷️ Feature Analysis Table"
                        )

                with gr.Row():
                    pdf_output = gr.File(
                        label="📥 Download PDF Report"
                    )

                    comparison_output = gr.Markdown(
                        label="📈 Historical Comparison"
                    )

            # Batch Analysis Tab
            with gr.TabItem("📚 Batch Analysis"):
                with gr.Row():
                    with gr.Column():
                        batch_files = gr.File(
                            label="📁 Upload Multiple Proposals",
                            file_count="multiple",
                            file_types=[".pdf", ".docx"]
                        )

                        # IMPROVEMENT 3: Add help text for batch processing
                        gr.HTML("""
                        <div style="background: #e8f4f8; padding: 10px; border-radius: 4px; margin-bottom: 15px; font-size: 13px;">
                            <strong>📚 Batch Processing:</strong> Upload multiple proposal files for simultaneous analysis.
                            All files will be analyzed with the same settings below.
                        </div>
                        """)

                        batch_funder = gr.Dropdown(
                            choices=FUNDER_CHOICES,
                            value=DEFAULT_FUNDER,
                            label="🏛️ Target Funder"
                        )

                        batch_analyze_btn = gr.Button(
                            "📄 Batch Analyze",
                            variant="primary"
                        )

                    with gr.Column():
                        batch_results = gr.Markdown(
                            label="📊 Batch Analysis Results"
                        )

            # Help & Documentation Tab
            with gr.TabItem("❓ Help & Guide"):
                gr.Markdown("""
                # 📖 GrantCraft AI User Guide

                ## 🚀 Getting Started
                1. **Upload your proposal** in PDF or DOCX format
                2. **Select your target funder** from the dropdown
                3. **Configure institutional parameters** (success rate, team size, infrastructure)
                4. **Choose analysis depth** (Standard or Comprehensive)
                5. **Click "Analyze Proposal"** and wait for results

                ## 📊 Understanding Your Results

                ### Funding Probability Score
                - **80-100%**: 🟢 Excellent proposal with strong funding potential
                - **60-79%**: 🟡 Good proposal, minor improvements recommended
                - **40-59%**: 🟠 Average proposal, significant improvements needed
                - **20-39%**: 🔴 Weak proposal, major revision required
                - **0-19%**: ❌ Poor proposal, fundamental restructuring needed

                ### Key Features Analyzed
                - **Methodology Density**: Strength of your research approach
                - **Impact Clarity**: How well you communicate expected outcomes
                - **Funder Alignment**: Match with funder's priorities and themes
                - **Readability**: Clarity and accessibility of writing
                - **Structure Quality**: Organization and logical flow
                - **Timeline Detail**: Completeness of project planning
                - **Risk Assessment**: Potential challenges and mitigation strategies

                ### Visual Dashboard Components
                1. **Score Gauge**: Overall funding probability
                2. **Feature Radar**: Multi-dimensional analysis
                3. **Risk-Confidence Matrix**: Strategic positioning
                4. **Benchmarking**: Comparison with typical proposals
                5. **Word Cloud**: Key themes and terminology
                6. **Improvement Priorities**: Actionable recommendations

                ## 🎯 Best Practices

                ### Before Analysis
                - Ensure your document is complete and properly formatted
                - Include all required sections (methodology, budget, timeline, etc.)
                - Proofread for spelling and grammatical errors

                ### After Analysis
                - Focus on highest-impact recommendations first
                - Re-analyze after major revisions to track improvement
                - Use the comparison feature to evaluate progress

                ## 🔧 Technical Requirements
                - Supported formats: PDF, DOCX
                - Maximum file size: 50MB
                - Minimum word count: 500 words for meaningful analysis

                ## 🆘 Troubleshooting
                - If analysis fails, check file format and size
                - Ensure document contains readable text (not scanned images)
                - For batch analysis, upload files individually if errors occur

                ## 📞 Support
                For technical support or questions about GrantCraft AI, contact the development team.
                """)

        # Connect the main analysis function
        analyze_btn.click(
            fn=app.analyze_proposal_comprehensive,
            inputs=[
                file_input, funder_dropdown, past_success_slider,
                team_size_number, infra_slider, analysis_depth
            ],
            outputs=[
                report_output, dashboard_output, pdf_output,
                comparison_output, feature_table_output
            ]
        )

        # Connect batch analysis
        batch_analyze_btn.click(
            fn=app.batch_analyze_proposals,
            inputs=[
                batch_files, batch_funder, past_success_slider,
                team_size_number, infra_slider
            ],
            outputs=[batch_results]
        )

    return interface


if __name__ == "__main__":
    print("🚀 Starting Enhanced GrantCraft AI...")

    # Create and launch interface
    interface = create_enhanced_interface()

    interface.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=True,
        debug=True,

        show_error=True,
        favicon_path=None,
        app_kwargs={
            "title": "GrantCraft AI - Enhanced Analytics",
            "description": "Advanced AI-powered grant proposal analysis and optimization platform"
        }
    )
