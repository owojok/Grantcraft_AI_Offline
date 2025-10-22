# src/analysis/objectives.py
import re
import spacy
from src.analysis.context import extract_proposal_context

def check_measurable_objectives(text, nlp):
    """
    Checks for measurable objectives in the proposal text.
    """
    feedback = []
    proposal_context = extract_proposal_context(text)

    # Only scan sections likely to contain objectives
    objective_sentences = []
    lines = text.split('\n')
    in_objectives_section = False

    for i, line in enumerate(lines):
        line_lower = line.lower().strip()

        # Start of objectives section
        if any(header in line_lower for header in [
            "objectives of the research", "specific objectives", "main objective",
            "research objectives", "1. objectives", "2. objectives", "3. objectives", "objectives:"
        ]):
            in_objectives_section = True
            continue

        # End of objectives section
        if in_objectives_section and any(header in line_lower for header in [
            "methodology", "theoretical framework", "literature review", "background",
            "statement of problem", "expected results", "innovation", "research methodology", "conclusion"
        ]):
            in_objectives_section = False
            continue

        # Collect sentences from objectives section
        if in_objectives_section and len(line.strip()) > 20:
            sentences = re.split(r'[.!?]+', line)
            for sentence in sentences:
                sentence_clean = sentence.strip()
                if len(sentence_clean) > 20 and "objective" in sentence_clean.lower():
                    objective_sentences.append(sentence_clean)

    vague_found = False
    for obj in objective_sentences:
        # Check if it's measurable
        if not any(term in obj.lower() for term in [
            "increase by", "reduce by", "%", "train ", "reach ", "measure", "target",
            "within", "by 2025", "by month", "in q", "over [0-9]+ months", "across [0-9]+", "by [0-9]{4}"
        ]):
            vague_found = True
            doc_obj = nlp(obj)

            # Extract action verb and target
            action_verbs = [token.lemma_ for token in doc_obj if token.pos_ == "VERB" and token.lemma_ not in ["be", "have", "do"]]
            targets = [token.text for token in doc_obj if token.dep_ in ["dobj", "pobj", "nsubjpass"] and len(token.text) > 3]

            action = action_verbs[0] if action_verbs else "implement"
            target = targets[0] if targets else "solution"

            # Generate SMART rewrite + example based on context
            if proposal_context["type"] == "cattle_rustling":
                smart_version, example = get_cattle_rustling_examples(obj, target, action, proposal_context)
            elif proposal_context["type"] == "grant_management":
                smart_version, example = get_grant_management_examples(obj, target, action, proposal_context)
            else:
                smart_version = f"“We will {action} {target} by 30% within 12 months using field experiments and surveys.”"
                example = f"“We will improve {target} by 30% within 1 year through pilot testing and stakeholder feedback.”"

            feedback.append(f"⚠️ Vague objective: “{obj[:100]}...”")
            feedback.append(f"  💡 SMART rewrite: {smart_version}")
            feedback.append(f"  ✅ Custom example: {example}")

    if not vague_found and objective_sentences:
        feedback.append("✅ Objectives are specific and measurable — strong proposal foundation.")

    return feedback

def get_cattle_rustling_examples(obj, target, action, context):
    if "develop" in obj.lower() or "design" in obj.lower():
        smart_version = f"“We will develop {target} and deploy it in 500 cattle across {context['location']} by Q4 2027, reducing {context['metric']} by 40% as measured by {context['stakeholders']}.“"
        example = f"“We will develop {context['tech']} and implant in 500 cattle across 4 Northern states, reducing rustling by 40% within 2 years.”"
    elif "determine" in obj.lower() or "map" in obj.lower():
        smart_version = f"“We will map {target} across {context['location']} by Month 6, covering 90% of high-risk zones using GPS-tracked herds and field interviews.”"
        example = f"“We will map migration routes of cattle and rustlers across Kaduna, Plateau, Benue, and Taraba by Month 6.”"
    elif "evaluate" in obj.lower():
        smart_version = f"“We will evaluate {target} over {context['timeframe']}, comparing collar vs. implant accuracy (95% vs 99%) in 200 test cattle.”"
        example = f"“We will evaluate GPS tracking methods over 2 years, testing 200 cattle with collars vs. implants.”"
    elif "validate" in obj.lower():
        smart_version = f"“We will validate {target} in 100 cattle over 6 months, achieving 99% retention rate under field conditions.”"
        example = f"“We will validate microchip durability in 100 cattle across dry and wet seasons, with 99% success rate.”"
    else:
        smart_version = f"“We will {action} {target} by 30% within {context['timeframe']} using {context['tech']}.“"
        example = f"“We will reduce cattle rustling by 40% within 2 years using implanted GPS microchips.”"
    return smart_version, example

def get_grant_management_examples(obj, target, action, context):
    if "develop" in obj.lower():
        smart_version = f"“We will develop {target} and deploy to 500 faculty by Month 6, reducing {context['metric']} by 50% through automated workflows.”"
        example = f"“We will develop the Grant360 platform and deploy to all UNIJOS researchers by Month 6, cutting approval time from 8 to 4 weeks.”"
    elif "integrate" in obj.lower():
        smart_version = f"“We will integrate {target} with Microsoft 365 by Month 2, achieving 95% user adoption via SSO and Teams alerts.”"
        example = f"“We will integrate SSO with Azure AD by Month 2, enabling one-click login for all users.”"
    elif "provide" in obj.lower():
        smart_version = f"“We will provide {target} to grant reviewers by Month 4, enabling real-time scoring and feedback via dashboards.”"
        example = f"“We will provide real-time analytics dashboards to RMO by Month 4, showing application status and bottlenecks.”"
    elif "automate" in obj.lower():
        smart_version = f"“We will automate {target} within {context['timeframe']}, reducing manual work by 80% using Power Automate.”"
        example = f"“We will automate notification workflows within 6 months, eliminating 80% of manual email follow-ups.”"
    else:
        smart_version = f"“We will {action} {target} by 30% within {context['timeframe']}.“"
        example = f"“We will improve grant accessibility by 50% within 6 months through centralized digital access.”"
    return smart_version, example
