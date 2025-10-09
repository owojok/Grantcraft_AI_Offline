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

# ... (the rest of the file remains the same until the create_enhanced_interface function) ...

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

                        # ... (the rest of the file continues) ...
