# src/config.py

# Funder choices for the dropdown menus
FUNDER_CHOICES = ["tetfund", "nsf", "nih", "european_commission", "general"]

# Default values for the Gradio interface
DEFAULT_FUNDER = "tetfund"
DEFAULT_PAST_SUCCESS = 0.7
DEFAULT_TEAM_SIZE = 5
DEFAULT_INFRA_SCORE = 4

# Analysis depth options
ANALYSIS_DEPTH_CHOICES = ["Standard", "Comprehensive"]
DEFAULT_ANALYSIS_DEPTH = "Standard"
