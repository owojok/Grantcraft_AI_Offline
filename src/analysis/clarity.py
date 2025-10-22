# src/analysis/clarity.py
import re

def check_passive_voice(text):
    """
    Checks for passive voice in the proposal text.
    """
    feedback = []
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

        rewrite = get_rewrite(original)
        example = get_example(text)

        feedback.append(f"  1.1 Original: \n      “{display_original}”\n")
        feedback.append(f"      💡 Rewrite: \n      “{rewrite}”\n")
        feedback.append(f"      ✅ Example: \n      “{example}”\n")

        if len(passive_matches) > 1:
            feedback.append(f"\n  → {len(passive_matches)-1} more passive sentences detected — apply the same fix.")
    else:
        feedback.append("✅ Active voice used throughout — strong, clear writing.")

    return feedback

def get_rewrite(original):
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
    return rewrite

def get_example(text):
    text_lower = text.lower()
    if "cattle" in text_lower and ("rustling" in text_lower or "tracker" in text_lower):
        return "We will deploy implantable GPS microchips in 500 cattle by Q4 2027, reducing rustling by 40%."
    elif "grant" in text_lower and ("unijos" in text_lower or "grant360" in text_lower):
        return "We will automate grant notifications within 6 months, reducing manual follow-ups by 80%."
    elif "kgis" in text_lower or "revenue" in text_lower:
        return "We will design marketing campaigns to boost revenue by 30% within 12 months."
    return "We will implement this using field-tested methods within the project timeline."
