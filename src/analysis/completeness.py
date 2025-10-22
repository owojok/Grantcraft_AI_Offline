# src/analysis/completeness.py
import re

def check_completeness(text):
    """
    Checks for budget, timeline, and funder themes in the proposal text.
    """
    feedback = []
    feedback.extend(check_budget(text))
    feedback.extend(check_timeline(text))
    feedback.extend(check_funder_themes(text))
    return feedback

def check_budget(text):
    """
    Checks for a budget section and numerical figures.
    """
    feedback = []
    budget_keywords = ["budget", "cost", "financial plan", "funding required", "expenditure", "allocation", "cost(ngn)", "cost (ngn)", "budget estimate"]
    budget_found = any(keyword in text.lower() for keyword in budget_keywords)

    if not budget_found:
        feedback.append("⚠️ No budget section found. Include a detailed budget with justification.")
    else:
        has_numbers = bool(re.search(r'(?:₦\s*[\d,\s]+|[\d,\s]+\s*(?:ngn|naira))', text, re.IGNORECASE))
        if not has_numbers:
            feedback.append("⚠️ Budget section found, but numerical figures are not cleanly formatted.")
            feedback.append("  💡 Tip: Use standard format: ₦48,540,550.00 (remove spaces) for professional clarity and reviewer trust.")
        else:
            feedback.append("✅ Budget includes numerical figures — good for reviewer clarity.")
    return feedback

def check_timeline(text):
    """
    Checks for a timeline section.
    """
    feedback = []
    timeline_words = [
        "timeline", "schedule", "month", "phase", "quarter",
        "deliverable", "milestone", "duration", "implementation period",
        "project period", "start date", "end date", "months",
        "years", "year", "2025", "2026", "2027"
    ]
    detected_triggers = [word for word in timeline_words if word in text.lower()]

    if not detected_triggers:
        feedback.append("⚠️ No timeline mentioned. Include a Gantt chart or milestone plan.")
    else:
        feedback.append(f"✅ Timeline detected via: {', '.join(detected_triggers[:3])}")
    return feedback

def check_funder_themes(text):
    """
    Checks for alignment with common funder themes.
    """
    feedback = []
    themes = ["education", "health", "climate", "gender", "rural", "innovation", "agriculture", "technology", "sustainability"]
    theme_matches = [theme for theme in themes if theme in text.lower()]
    if len(theme_matches) == 0:
        feedback.append("⚠️ No alignment with common funder priorities. Consider adding relevance to education, health, climate, gender, rural, innovation, agriculture, technology, or sustainability.")
    return feedback
