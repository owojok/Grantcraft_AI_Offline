# src/grant_analyzer.py
import PyPDF2
import pdfplumber
from docx import Document
import spacy
import os
import re

def sanitize_text(text):
    """
    Clean text for PDF/Chart rendering — remove invisible chars, normalize whitespace, fix encoding.
    """
    if not text:
        return text
    
    import re
    
    # Step 1: Remove invisible Unicode (zero-width spaces, etc.)
    text = re.sub(r'[\u200b-\u200d\ufeff]', '', text)
    
    # Step 2: Normalize whitespace — collapse multiple spaces/tabs/newlines
    text = re.sub(r'\s+', ' ', text)
    
    # Step 3: Fix currency symbol — "N " → "₦"
    text = re.sub(r'\bN\s+', '₦', text)
    
    # Step 4: Strip leading/trailing whitespace
    text = text.strip()
    
    # Step 5: Ensure UTF-8 encoding (Python 3 strings are Unicode, but this ensures clean output)
    try:
        text = text.encode('utf-8').decode('utf-8')
    except:
        pass  # Fallback if encoding fails
    
    return text

# Load NLP model (cached after first run)
nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF using pdfplumber (better layout preservation)"""
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    
    import pdfplumber
    
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return sanitize_text(text)

def extract_text_from_docx(docx_path):
    """Extract text from DOCX — including headers/footers, in reading order"""
    from docx import Document
    full_text = []
    
    doc = Document(docx_path)
    
    # Extract headers
    for section in doc.sections:
        header = section.header
        for para in header.paragraphs:
            if para.text.strip():
                full_text.append(para.text)
    
    # Extract main body
    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text)
    
    # Extract footers
    for section in doc.sections:
        footer = section.footer
        for para in footer.paragraphs:
            if para.text.strip():
                full_text.append(para.text)
    
    # Extract tables
    for table in doc.tables:
        for row in table.rows:
            row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
            if row_text:
                full_text.append(row_text)
    
    return sanitize_text("\n".join(full_text))

    # Extract proposal context for smart examples
    def extract_proposal_context(text):
        context = {}
        # Detect domain
        if "cattle" in text.lower() and ("rustling" in text.lower() or "tracker" in text.lower()):
            context["domain"] = "cattle_tracking"
            context["location"] = "Nigeria" if "nigeria" in text.lower() else "region"
            context["tech"] = "GPS microchip" if "microchip" in text.lower() else "GPS tracker"
            context["timeframe"] = "2 years" if "2 years" in text.lower() else "12 months"
            context["metric"] = "rustling incidents" if "rustling" in text.lower() else "tracking accuracy"
        elif "grant" in text.lower() and "unijos" in text.lower():
            context["domain"] = "grant_management"
            context["location"] = "University of Jos"
            context["tech"] = "digital platform"
            context["timeframe"] = "6 months"
            context["metric"] = "processing time"
        else:
            context["domain"] = "general_research"
            context["location"] = "study area"
            context["tech"] = "solution"
            context["timeframe"] = "project period"
            context["metric"] = "impact"
        return context

    proposal_context = extract_proposal_context(text)

def extract_proposal_title(text):
    """
    Extract proposal title from text.
    Looks for patterns like "Proposal for...", "Project: ...", or first heading after "Proposal"
    """
    import re
    
    # Try to find explicit title patterns
    patterns = [
        r"(?:proposal|project proposal|grant proposal)[\s:]+([^\n]+)",
        r"system project proposal[^\n]*",
        r"title[:\s]*([^\n]+)",
        r"project[:\s]*([^\n]+)",
        r"([^\n]+)\s*—\s*grant application",  # Matches "UNIJOS Grant360 — Grant Application"
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            title = match.group(1).strip() if len(match.groups()) > 0 else match.group(0).strip()
            # Clean title
            title = re.sub(r'^[^\w]+', '', title)  # Remove leading non-word chars
            title = re.sub(r'\s+', ' ', title)     # Normalize spaces
            return title[:100]  # Truncate if too long
    
    # Fallback: Use first non-empty line after "Proposal" or "Project"
    lines = text.split('\n')
    for i, line in enumerate(lines):
        if "proposal" in line.lower() or "project" in line.lower():
            if i+1 < len(lines) and len(lines[i+1].strip()) > 10:
                return lines[i+1].strip()[:100]
    
    # Last fallback
    return "Untitled Proposal"

def extract_text(file_path):
    """Auto-detect file type and extract text"""
    if file_path.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.lower().endswith(".docx"):
        return extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file type. Please upload .pdf or .docx")

def analyze_proposal(text):
    """Analyze proposal text and return feedback"""
    print(f"\n🔍 DEBUG: First 1000 chars of extracted text:\n{text[:1000]}\n")
    
    doc = nlp(text.lower())
    feedback = []

        # 1. Check for measurable objectives — CONTEXT-AWARE, SECTION-SPECIFIC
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

    proposal_context = extract_proposal_context(text)

    # Only scan sections likely to contain objectives
    objective_sentences = []
    lines = text.split('\n')
    in_objectives_section = False

    for i, line in enumerate(lines):
        line_lower = line.lower().strip()
        
        # Start of objectives section
        if any(header in line_lower for header in [
            "objectives of the research", 
            "specific objectives", 
            "main objective", 
            "research objectives",
            "1. objectives", "2. objectives", "3. objectives",
            "objectives:"
        ]):
            in_objectives_section = True
            continue
        
        # End of objectives section
        if in_objectives_section and any(header in line_lower for header in [
            "methodology", "theoretical framework", "literature review", 
            "background", "statement of problem", "expected results",
            "innovation", "research methodology", "conclusion"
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
            "increase by", "reduce by", "%", "train ", "reach ", 
            "measure", "target", "within", "by 2025", "by month", 
            "in q", "over [0-9]+ months", "across [0-9]+", "by [0-9]{4}"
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
                if "develop" in obj.lower() or "design" in obj.lower():
                    smart_version = f"“We will develop {target} and deploy it in 500 cattle across {proposal_context['location']} by Q4 2027, reducing {proposal_context['metric']} by 40% as measured by {proposal_context['stakeholders']}.“"
                    example = f"“We will develop {proposal_context['tech']} and implant in 500 cattle across 4 Northern states, reducing rustling by 40% within 2 years.”"
                elif "determine" in obj.lower() or "map" in obj.lower():
                    smart_version = f"“We will map {target} across {proposal_context['location']} by Month 6, covering 90% of high-risk zones using GPS-tracked herds and field interviews.”"
                    example = f"“We will map migration routes of cattle and rustlers across Kaduna, Plateau, Benue, and Taraba by Month 6.”"
                elif "evaluate" in obj.lower():
                    smart_version = f"“We will evaluate {target} over {proposal_context['timeframe']}, comparing collar vs. implant accuracy (95% vs 99%) in 200 test cattle.”"
                    example = f"“We will evaluate GPS tracking methods over 2 years, testing 200 cattle with collars vs. implants.”"
                elif "validate" in obj.lower():
                    smart_version = f"“We will validate {target} in 100 cattle over 6 months, achieving 99% retention rate under field conditions.”"
                    example = f"“We will validate microchip durability in 100 cattle across dry and wet seasons, with 99% success rate.”"
                else:
                    smart_version = f"“We will {action} {target} by 30% within {proposal_context['timeframe']} using {proposal_context['tech']}.“"
                    example = f"“We will reduce cattle rustling by 40% within 2 years using implanted GPS microchips.”"
            
            elif proposal_context["type"] == "grant_management":
                if "develop" in obj.lower():
                    smart_version = f"“We will develop {target} and deploy to 500 faculty by Month 6, reducing {proposal_context['metric']} by 50% through automated workflows.”"
                    example = f"“We will develop the Grant360 platform and deploy to all UNIJOS researchers by Month 6, cutting approval time from 8 to 4 weeks.”"
                elif "integrate" in obj.lower():
                    smart_version = f"“We will integrate {target} with Microsoft 365 by Month 2, achieving 95% user adoption via SSO and Teams alerts.”"
                    example = f"“We will integrate SSO with Azure AD by Month 2, enabling one-click login for all users.”"
                elif "provide" in obj.lower():
                    smart_version = f"“We will provide {target} to grant reviewers by Month 4, enabling real-time scoring and feedback via dashboards.”"
                    example = f"“We will provide real-time analytics dashboards to RMO by Month 4, showing application status and bottlenecks.”"
                elif "automate" in obj.lower():
                    smart_version = f"“We will automate {target} within {proposal_context['timeframe']}, reducing manual work by 80% using Power Automate.”"
                    example = f"“We will automate notification workflows within 6 months, eliminating 80% of manual email follow-ups.”"
                else:
                    smart_version = f"“We will {action} {target} by 30% within {proposal_context['timeframe']}.“"
                    example = f"“We will improve grant accessibility by 50% within 6 months through centralized digital access.”"
            
            else:
                # Fallback for general research
                smart_version = f"“We will {action} {target} by 30% within 12 months using field experiments and surveys.”"
                example = f"“We will improve {target} by 30% within 1 year through pilot testing and stakeholder feedback.”"

            feedback.append(f"⚠️ Vague objective: “{obj[:100]}...”")
            feedback.append(f"  💡 SMART rewrite: {smart_version}")
            feedback.append(f"  ✅ Custom example: {example}")
    
    if not vague_found and objective_sentences:
        feedback.append("✅ Objectives are specific and measurable — strong proposal foundation.")
    
       # 2. Check passive voice — SINGLE EXAMPLE, CLEAN OUTPUT
    passive_patterns = [
        r"\bwas\b", r"\bwere\b", r"\bhas been\b", r"\bhad been\b", 
        r"\bwill be\b", r"\bis being\b", r"\bare being\b", 
        r"\bwas being\b", r"\bwere being\b"
    ]
    
    passive_matches = []
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    for sentence in sentences:
        sentence_clean = sentence.strip()
        if len(sentence_clean) < 15:
            continue
        for pattern in passive_patterns:
            if re.search(pattern, sentence_clean, re.IGNORECASE):
                passive_matches.append(sentence_clean)
                break
    
    if passive_matches:
        feedback.append("\n⚠️ PASSIVE VOICE DETECTED — Here’s how to fix it:\n")
        
        original = passive_matches[0]
        
        if len(original) > 150:
            split_pos = original[:150].rfind(' ')
            if split_pos == -1:
                split_pos = 150
            display_original = original[:split_pos] + "..."
        else:
            display_original = original
        
        rewrite = original
        try:
            if "will be" in original.lower():
                rewrite = re.sub(r'will be (\w+)', lambda m: f"we will {m.group(1)[:-2] if m.group(1).endswith(('ed', 'en')) else m.group(1)}", original, flags=re.IGNORECASE)
            elif "is being" in original.lower() or "are being" in original.lower():
                rewrite = re.sub(r'(is|are) being (\w+)', lambda m: f"we {'are' if m.group(1) == 'are' else 'are'} {m.group(2)[:-2] if m.group(2).endswith(('ed', 'en')) else m.group(2)}", original, flags=re.IGNORECASE)
            elif "was" in original.lower():
                rewrite = re.sub(r'\bwas (\w+)', lambda m: f"we were {m.group(1)[:-2] if m.group(1).endswith(('ed', 'en')) else m.group(1)}", original, flags=re.IGNORECASE)
            elif "has been" in original.lower():
                rewrite = re.sub(r'has been (\w+)', lambda m: f"we have {m.group(1)[:-2] if m.group(1).endswith(('ed', 'en')) else m.group(1)}", original, flags=re.IGNORECASE)
            else:
                if not original.lower().startswith("we "):
                    rewrite = "We will " + original[0].lower() + original[1:]
        except:
            rewrite = "We will address this in active voice during revision."
        
        example = "We will implement this using field-tested methods within the project timeline."
        text_lower = text.lower()
        if "cattle" in text_lower and ("rustling" in text_lower or "tracker" in text_lower):
            example = "We will deploy implantable GPS microchips in 500 cattle by Q4 2027, reducing rustling by 40%."
        elif "grant" in text_lower and ("unijos" in text_lower or "grant360" in text_lower):
            example = "We will automate grant notifications within 6 months, reducing manual follow-ups by 80%."
        elif "kgis" in text_lower or "revenue" in text_lower:
            example = "We will design marketing campaigns to boost revenue by 30% within 12 months."

        feedback.append(f"  1.1 Original: \n      “{display_original}”\n")
        feedback.append(f"      💡 Rewrite: \n      “{rewrite}”\n")
        feedback.append(f"      ✅ Example: \n      “{example}”\n")
        
        if len(passive_matches) > 1:
            feedback.append(f"\n  → {len(passive_matches)-1} more passive sentences detected — apply the same fix.")
    else:
        feedback.append("✅ Active voice used throughout — strong, clear writing.")
    
    # 3. Budget mention — enhanced with ₦ symbol support
    budget_keywords = ["budget", "cost", "financial plan", "funding required", "expenditure", "allocation", "cost(ngn)", "cost (ngn)", "budget estimate"]
    budget_found = any(keyword in text.lower() for keyword in budget_keywords)
    
    if not budget_found:
        feedback.append("⚠️ No budget section found. Include a detailed budget with justification.")
    else:
        # Check if it includes numerical figures — support ₦, NGN, Naira, etc.
        # Matches: ₦10,000,000 | 10,000,000 NGN | ₦ 5 million | etc.
        # Handle spaces in numbers: "48 , 540 , 550" → still a number
        has_numbers = bool(re.search(r'(?:₦\s*[\d,\s]+|[\d,\s]+\s*(?:ngn|naira))', text, re.IGNORECASE))
    if not has_numbers:
            feedback.append("⚠️ Budget section found, but numerical figures are not cleanly formatted.")
            feedback.append("  💡 Tip: Use standard format: ₦48,540,550.00 (remove spaces) for professional clarity and reviewer trust.")
    else:
            feedback.append("✅ Budget includes numerical figures — good for reviewer clarity.")
    # 4. Check timeline — enhanced with year, month, duration keywords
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
    # 5. Check funder themes
    themes = ["education", "health", "climate", "gender", "rural", "innovation", "agriculture", "technology", "sustainability"]
    theme_matches = [theme for theme in themes if theme in text.lower()]
    if len(theme_matches) == 0:
        feedback.append("⚠️ No alignment with common funder priorities. Consider adding relevance to education, health, climate, gender, rural, innovation, agriculture, technology, or sustainability.")

    return feedback
import re

def detect_budget_scope_alignment(text, budget_total=None):
    """
    Detect if budget aligns with project scope — tailored for researchers, NGOs, universities.
    Uses real context from grant360.pdf.
    Returns: (alignment_flag, feedback_message)
    """
    # STEP 1: Extract budget total if not provided
    if budget_total is None:
        # Look for "Total: ₦13,200,000" or similar
        budget_match = re.search(r'(?:total|grand total)[:\s]*₦?[\s]*([\d,]+)', text, re.IGNORECASE)
        if budget_match:
            budget_total = float(budget_match.group(1).replace(',', ''))
        else:
            # Try to sum line items from "Budget Estimate" table
            lines = text.split('\n')
            total = 0
            in_budget = False
            for line in lines:
                if "Budget Estimate" in line:
                    in_budget = True
                    continue
                if in_budget and ("Conclusion" in line or "Account Details" in line or "Prepared By" in line):
                    break
                # Match: "Software Development | ₦10,000,000"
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
def main(file_path):
    print(f"📄 Processing: {file_path}")
    try:
        # Step 1: Extract text
        text = extract_text(file_path)
        word_count = len(text.split())
        print(f"📝 Extracted {word_count} words.")
        
        # Step 2: Analyze
        feedback = analyze_proposal(text)
        
        # Step 3: Output results to console
        print("\n🔍 Feedback Report:")
        for i, msg in enumerate(feedback, 1):
            print(f"{i}. {msg}")
            
        # Step 4: Save to file using UTF-8
        output_file = os.path.join("outputs", "feedback_report.txt")
        os.makedirs("outputs", exist_ok=True)
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("GRANTCRAFT AI FEEDBACK REPORT\n")
            f.write("="*50 + "\n")
            f.write(f"File: {os.path.basename(file_path)}\n")
            f.write(f"Date: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("\nFeedback:\n")
            for msg in feedback:
                f.write(msg + "\n")
        print(f"\n✅ Saved report to: {output_file}")

    except Exception as e:
        print(f"❌ Error: {e}")