# src/analysis/alignment.py
import re

def detect_budget_scope_alignment(text, budget_total=None):
    """
    Detect if budget aligns with project scope — tailored for researchers, NGOs, universities.
    Uses real context from grant360.pdf.
    Returns: (alignment_flag, feedback_message)
    """
    # STEP 1: Extract budget total if not provided
    if budget_total is None:
        budget_match = re.search(r'(?:total|grand total)[:\s]*₦?[\s]*([\d,]+)', text, re.IGNORECASE)
        if budget_match:
            budget_total = float(budget_match.group(1).replace(',', ''))
        else:
            lines = text.split('\n')
            total = 0
            in_budget = False
            for line in lines:
                if "Budget Estimate" in line:
                    in_budget = True
                    continue
                if in_budget and ("Conclusion" in line or "Account Details" in line or "Prepared By" in line):
                    break
                match = re.search(r'₦[\s]*([\d,]+)', line)
                if match:
                    try:
                        total += float(match.group(1).replace(',', ''))
                    except:
                        continue
            budget_total = total if total > 0 else None

    if budget_total is None:
        return "❓", "⚠️ Could not detect budget total — alignment check skipped."

    # STEP 2: Calculate SCOPE SCORE (0–10) based on project complexity
    scope_score = 0
    scope_details = []

    # A. Timeline → "6 Months" detected
    if "6 months" in text.lower() or "six months" in text.lower():
        scope_score += 2
        scope_details.append("6-month timeline")

    # B. Team & Roles → Detect implied roles
    role_indicators = [
        "developers", "designers", "engineers", "ict staff",
        "trainers", "documentation", "support", "administrator"
    ]
    role_count = sum(text.lower().count(role) for role in role_indicators)
    if role_count >= 3:
        scope_score += 3
        scope_details.append(f"Team of {role_count}+ roles (developers, trainers, ICT)")
    else:
        scope_score += 1
        scope_details.append("Small team implied")

    # C. Activities (NGO/Research context)
    activity_keywords = [
        "fieldwork", "community engagement", "training workshop",
        "baseline survey", "endline survey", "impact evaluation",
        "focus group", "interview", "data collection", "mobile data",
        "stakeholder meeting", "policy brief", "report dissemination",
        "system development", "integration", "testing", "deployment",
        "training", "documentation", "support"
    ]
    activity_count = sum(text.lower().count(activity) for activity in activity_keywords)
    if activity_count >= 5:
        scope_score += 3
        scope_details.append(f"Complex activities ({activity_count} types)")
    elif activity_count >= 3:
        scope_score += 2
        scope_details.append(f"Moderate activities ({activity_count} types)")
    else:
        scope_score += 1
        scope_details.append(f"Simple activities ({activity_count} types)")

    # D. Tech/System Complexity
    tech_keywords = [
        "microsoft 365", "azure", "api", "integration", "dashboard",
        "database", "cloud", "mobile app", "web platform", "ss"
    ]
    tech_count = sum(text.lower().count(keyword) for keyword in tech_keywords)
    if tech_count >= 3:
        scope_score += 2
        scope_details.append(f"Complex tech ({tech_count} keywords)")
    else:
        scope_score += 1
        scope_details.append("Simple tech")

    # STEP 3: Determine expected budget range based on scope score
    if scope_score <= 3:  # Low complexity
        expected_range = (500000, 2000000)
        scope_level = "low"
    elif scope_score <= 6:  # Medium complexity
        expected_range = (2000000, 10000000)
        scope_level = "medium"
    else:  # High complexity
        expected_range = (10000000, 50000000)
        scope_level = "high"

    # STEP 4: Compare and generate feedback
    if budget_total < expected_range[0]:
        return "🔴", f"Budget of ₦{budget_total:,.0f} seems too low for a {scope_level}-scope project. Consider re-evaluating costs."
    elif budget_total > expected_range[1]:
        return "🟡", f"Budget of ₦{budget_total:,.0f} seems high for a {scope_level}-scope project. Ensure all costs are justified."
    else:
        return "✅", f"Budget of ₦{budget_total:,.0f} aligns well with the {scope_level}-scope project."
