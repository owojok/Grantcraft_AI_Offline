# src/analysis/context.py

def extract_proposal_context(text):
    """Detect proposal type and extract context for SMART examples"""
    context = {}
    text_lower = text.lower()

    # Cattle rustling proposal
    if "cattle" in text_lower and ("rustling" in text_lower or "tracker" in text_lower):
        context["type"] = "cattle_rustling"
        context["primary_subject"] = "cattle"
        context["location"] = "Northern Nigeria" if "northern" in text_lower else "Nigeria"
        context["tech"] = "implantable GPS microchip"
        context["timeframe"] = "2 years"
        context["metric"] = "cattle rustling incidents"
        context["stakeholders"] = "herders, Miyetti Allah, police"

    # Grant management proposal (UNIJOS Grant360)
    elif "grant" in text_lower and ("unijos" in text_lower or "grant360" in text_lower):
        context["type"] = "grant_management"
        context["primary_subject"] = "grant applications"
        context["location"] = "University of Jos"
        context["tech"] = "digital platform"
        context["timeframe"] = "6 months"
        context["metric"] = "processing time"
        context["stakeholders"] = "faculty, researchers, RMO"

    # Default fallback
    else:
        context["type"] = "general_research"
        context["primary_subject"] = "project"
        context["location"] = "study area"
        context["tech"] = "solution"
        context["timeframe"] = "project period"
        context["metric"] = "impact"
        context["stakeholders"] = "stakeholders"

    return context
