# src/utils/text_sanitizer.py
import re

def sanitize_text(text):
    """
    Clean text for PDF/Chart rendering — remove invisible chars, normalize whitespace, fix encoding.
    """
    if not text:
        return text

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
