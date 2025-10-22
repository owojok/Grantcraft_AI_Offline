# src/grant_analyzer.py
import spacy
from src.config import SPACY_MODEL
from src.utils.text_extraction import extract_text
from src.analysis.objectives import check_measurable_objectives
from src.analysis.clarity import check_passive_voice
from src.analysis.completeness import check_completeness
from src.analysis.alignment import detect_budget_scope_alignment
from src.reporting.feedback_generator import generate_feedback_report

def analyze_proposal(text, nlp):
    """
    Analyzes the proposal text using the modularized analysis functions.
    """
    feedback = []
    feedback.extend(check_measurable_objectives(text, nlp))
    feedback.extend(check_passive_voice(text))
    feedback.extend(check_completeness(text))
    
    alignment_flag, alignment_message = detect_budget_scope_alignment(text)
    feedback.append(f"{alignment_flag} {alignment_message}")
    
    return feedback

def analyze_and_generate_report(file_path):
    """
    Orchestrates the analysis and feedback generation process.
    """
    print(f"📄 Processing: {file_path}")
    try:
        # Step 1: Extract text
        text = extract_text(file_path)
        word_count = len(text.split())
        print(f"📝 Extracted {word_count} words.")
        
        # Step 2: Load NLP model
        nlp = spacy.load(SPACY_MODEL)

        # Step 3: Analyze
        feedback = analyze_proposal(text, nlp)
        
        # Step 4: Generate report
        output_file = generate_feedback_report(file_path, feedback)
        print(f"\n✅ Saved report to: {output_file}")

    except Exception as e:
        print(f"❌ Error: {e}")
