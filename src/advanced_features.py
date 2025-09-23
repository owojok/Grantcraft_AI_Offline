# src/advanced_features.py
import re
import numpy as np
import pandas as pd
from collections import Counter
import textstat
from textstat import flesch_reading_ease, flesch_kincaid_grade, automated_readability_index
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.sentiment import SentimentIntensityAnalyzer
import warnings

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

warnings.filterwarnings('ignore')

# Funder-specific themes and keywords
FUNDER_THEMES = {
    "tetfund": {
        "education": 8.0, "research": 9.0, "university": 7.0, "academic": 6.0,
        "teaching": 7.0, "learning": 8.0, "student": 7.0, "curriculum": 6.0,
        "infrastructure": 8.0, "capacity": 7.0, "training": 8.0, "development": 7.0,
        "innovation": 6.0, "technology": 7.0, "quality": 6.0, "tertiary": 9.0,
        "higher": 8.0, "institution": 7.0, "faculty": 6.0, "scholarship": 7.0
    },
    "nsf": {
        "research": 9.0, "science": 8.0, "innovation": 8.0, "methodology": 7.0,
        "hypothesis": 6.0, "experiment": 7.0, "analysis": 6.0, "discovery": 7.0,
        "knowledge": 6.0, "investigation": 7.0, "scientific": 8.0, "technology": 7.0,
        "engineering": 8.0, "mathematics": 7.0, "data": 6.0, "evidence": 7.0,
        "theory": 6.0, "model": 6.0, "collaboration": 7.0, "interdisciplinary": 8.0
    },
    "nih": {
        "health": 9.0, "medical": 8.0, "clinical": 8.0, "biomedical": 8.0,
        "disease": 7.0, "treatment": 8.0, "therapy": 7.0, "patient": 8.0,
        "healthcare": 7.0, "diagnosis": 7.0, "prevention": 8.0, "research": 9.0,
        "translational": 8.0, "intervention": 7.0, "outcome": 7.0, "epidemiological": 6.0,
        "pharmaceutical": 6.0, "genomic": 7.0, "molecular": 6.0, "cellular": 6.0
    },
    "european_commission": {
        "innovation": 9.0, "excellence": 8.0, "impact": 9.0, "collaboration": 8.0,
        "european": 8.0, "sustainability": 8.0, "societal": 7.0, "transnational": 7.0,
        "horizon": 7.0, "breakthrough": 6.0, "transformation": 7.0, "competitiveness": 6.0,
        "integration": 6.0, "mobility": 6.0, "network": 7.0, "partnership": 7.0,
        "dissemination": 7.0, "exploitation": 6.0, "commercialization": 6.0, "scalability": 7.0
    },
    "general": {
        "objective": 7.0, "methodology": 8.0, "impact": 8.0, "sustainability": 7.0,
        "innovation": 7.0, "collaboration": 6.0, "evaluation": 7.0, "dissemination": 6.0,
        "capacity": 6.0, "training": 6.0, "research": 7.0, "development": 6.0,
        "implementation": 7.0, "community": 6.0, "stakeholder": 6.0, "outcome": 7.0,
        "deliverable": 6.0, "milestone": 6.0, "timeline": 6.0, "budget": 5.0
    }
}

# Risk indicators
RISK_INDICATORS = [
    "challenging", "difficult", "complex", "unprecedented", "uncertain", "risky",
    "ambitious", "novel", "exploratory", "preliminary", "limited", "constraints",
    "barriers", "obstacles", "issues", "problems", "concerns", "limitations",
    "assumptions", "dependencies", "potential failure", "high risk", "low probability"
]

# Confidence indicators
CONFIDENCE_INDICATORS = [
    "proven", "validated", "established", "demonstrated", "confirmed", "verified",
    "successful", "effective", "robust", "reliable", "strong", "solid",
    "comprehensive", "thorough", "extensive", "significant", "substantial",
    "evidence-based", "data-driven", "well-documented", "peer-reviewed", "published"
]

# Methodology keywords
METHODOLOGY_KEYWORDS = [
    "methodology", "method", "approach", "technique", "procedure", "protocol",
    "framework", "model", "algorithm", "design", "strategy", "process",
    "systematic", "rigorous", "controlled", "experimental", "empirical",
    "quantitative", "qualitative", "mixed-methods", "longitudinal", "cross-sectional"
]

# Impact keywords
IMPACT_KEYWORDS = [
    "impact", "outcome", "result", "effect", "benefit", "improvement",
    "advancement", "breakthrough", "contribution", "significance", "value",
    "transformation", "change", "influence", "difference", "achievement",
    "success", "progress", "development", "enhancement", "optimization"
]

def extract_advanced_features(text, funder_theme="general", past_success=0.7, 
                             team_size=5, infra_score=4):
    """
    Extract comprehensive features from grant proposal text
    
    Args:
        text (str): The proposal text
        funder_theme (str): Target funder type
        past_success (float): Past success rate (0-1)
        team_size (int): Number of team members
        infra_score (int): Infrastructure score (1-5)
    
    Returns:
        dict: Dictionary of extracted features
    """
    
    # Initialize feature dictionary
    features = {}
    
    # Basic text statistics
    words = word_tokenize(text.lower())
    sentences = sent_tokenize(text)
    paragraphs = text.split('\n\n')
    
    features['word_count'] = len(words)
    features['sentence_count'] = len(sentences)
    features['paragraph_count'] = len([p for p in paragraphs if p.strip()])
    features['avg_sentence_length'] = features['word_count'] / max(features['sentence_count'], 1)
    features['avg_paragraph_length'] = features['sentence_count'] / max(features['paragraph_count'], 1)
    
    # Readability metrics
    try:
        features['flesch_reading_ease'] = flesch_reading_ease(text)
        features['flesch_kincaid_grade'] = flesch_kincaid_grade(text)
        features['automated_readability'] = automated_readability_index(text)
        features['reading_time_minutes'] = features['word_count'] / 200  # Average reading speed
    except:
        # Fallback values if textstat fails
        features['flesch_reading_ease'] = 50.0
        features['flesch_kincaid_grade'] = 10.0
        features['automated_readability'] = 10.0
        features['reading_time_minutes'] = features['word_count'] / 200
    
    # Content density analysis
    features['methodology_density'] = _calculate_keyword_density(text, METHODOLOGY_KEYWORDS)
    features['impact_density'] = _calculate_keyword_density(text, IMPACT_KEYWORDS)
    
    # Funder alignment
    features['funder_alignment_score'] = _calculate_funder_alignment(text, funder_theme)
    features['matched_theme_count'] = _count_matched_themes(text, funder_theme)
    features['theme_diversity'] = _calculate_theme_diversity(text, funder_theme)
    
    # Risk and confidence analysis
    features['risk_indicator_ratio'] = _calculate_keyword_density(text, RISK_INDICATORS)
    features['confidence_score'] = _calculate_keyword_density(text, CONFIDENCE_INDICATORS)
    
    # Sentiment analysis
    try:
        sia = SentimentIntensityAnalyzer()
        sentiment_scores = sia.polarity_scores(text)
        features['sentiment_positive'] = sentiment_scores['pos']
        features['sentiment_negative'] = sentiment_scores['neg']
        features['sentiment_neutral'] = sentiment_scores['neu']
        features['sentiment_compound'] = sentiment_scores['compound']
    except:
        features['sentiment_positive'] = 0.5
        features['sentiment_negative'] = 0.1
        features['sentiment_neutral'] = 0.4
        features['sentiment_compound'] = 0.0
    
    # Structural analysis
    features['heading_count'] = len(re.findall(r'^#+\s+|\n#+\s+', text))
    features['bullet_point_count'] = len(re.findall(r'^\s*[-*+]\s+|^\s*\d+\.\s+', text, re.MULTILINE))
    features['table_count'] = text.lower().count('table') + text.count('|')
    features['figure_count'] = text.lower().count('figure') + text.lower().count('chart') + text.lower().count('graph')
    
    # Content sections detection
    features['has_abstract'] = 1 if _has_section(text, ['abstract', 'summary', 'executive summary']) else 0
    features['has_methodology'] = 1 if _has_section(text, METHODOLOGY_KEYWORDS[:5]) else 0
    features['has_literature_review'] = 1 if _has_section(text, ['literature', 'background', 'prior work']) else 0
    features['has_evaluation_plan'] = 1 if _has_section(text, ['evaluation', 'assessment', 'metrics', 'validation']) else 0
    features['has_timeline'] = 1 if _has_section(text, ['timeline', 'schedule', 'milestones', 'gantt']) else 0
    features['has_budget'] = 1 if _has_section(text, ['budget', 'cost', 'funding', 'financial']) else 0
    features['has_team_info'] = 1 if _has_section(text, ['team', 'personnel', 'staff', 'investigator']) else 0
    features['has_references'] = 1 if _has_section(text, ['references', 'bibliography', 'citations']) else 0
    
    # Advanced content analysis
    features['timeline_richness'] = _analyze_timeline_detail(text)
    features['budget_detail_score'] = _analyze_budget_detail(text)
    features['collaboration_mentions'] = _count_collaboration_indicators(text)
    features['innovation_score'] = _calculate_innovation_score(text)
    
    # Data and evidence indicators
    features['has_pilot_data'] = 1 if _has_pilot_data(text) else 0
    features['statistical_mentions'] = _count_statistical_terms(text)
    features['evidence_quality'] = _assess_evidence_quality(text)
    
    # Linguistic complexity
    features['lexical_diversity'] = _calculate_lexical_diversity(words)
    features['technical_term_ratio'] = _calculate_technical_term_ratio(words)
    features['passive_voice_ratio'] = _calculate_passive_voice_ratio(text)
    
    # Citation and reference analysis
    features['citation_count'] = _count_citations(text)
    features['recent_citation_ratio'] = _analyze_citation_recency(text)
    
    # Institutional and team features
    features['past_success_rate'] = past_success
    features['team_size'] = team_size
    features['infrastructure_score'] = infra_score
    
    # Derived composite scores
    features['overall_structure_score'] = _calculate_structure_score(features)
    features['content_quality_score'] = _calculate_content_quality_score(features)
    features['presentation_quality'] = _calculate_presentation_quality(features)
    
    return features

def _calculate_keyword_density(text, keywords):
    """Calculate density of keywords in text"""
    text_lower = text.lower()
    total_words = len(text_lower.split())
    
    if total_words == 0:
        return 0.0
    
    keyword_count = 0
    for keyword in keywords:
        # Use word boundaries to avoid partial matches
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        matches = len(re.findall(pattern, text_lower))
        keyword_count += matches
    
    return (keyword_count / total_words) * 100

def _calculate_funder_alignment(text, funder_theme):
    """Calculate alignment with specific funder themes"""
    if funder_theme not in FUNDER_THEMES:
        funder_theme = "general"
    
    theme_keywords = FUNDER_THEMES[funder_theme]
    text_lower = text.lower()
    
    alignment_score = 0.0
    total_weight = 0.0
    
    for keyword, weight in theme_keywords.items():
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        matches = len(re.findall(pattern, text_lower))
        if matches > 0:
            # Diminishing returns for repeated mentions
            normalized_matches = min(matches, 5) / 5.0
            alignment_score += normalized_matches * weight
        total_weight += weight
    
    return (alignment_score / total_weight) * 10 if total_weight > 0 else 0.0

def _count_matched_themes(text, funder_theme):
    """Count how many theme keywords are present"""
    if funder_theme not in FUNDER_THEMES:
        funder_theme = "general"
    
    theme_keywords = FUNDER_THEMES[funder_theme]
    text_lower = text.lower()
    
    matched_count = 0
    for keyword in theme_keywords:
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        if re.search(pattern, text_lower):
            matched_count += 1
    
    return matched_count

def _calculate_theme_diversity(text, funder_theme):
    """Calculate diversity of themes covered"""
    if funder_theme not in FUNDER_THEMES:
        funder_theme = "general"
    
    theme_keywords = FUNDER_THEMES[funder_theme]
    text_lower = text.lower()
    
    theme_presence = []
    for keyword, weight in theme_keywords.items():
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        matches = len(re.findall(pattern, text_lower))
        if matches > 0:
            theme_presence.append(min(matches, 3))  # Cap at 3 mentions
    
    if not theme_presence:
        return 0.0
    
    # Calculate Shannon diversity index
    total = sum(theme_presence)
    if total == 0:
        return 0.0
    
    diversity = 0.0
    for count in theme_presence:
        if count > 0:
            p = count / total
            diversity -= p * np.log2(p)
    
    # Normalize to 0-1 range
    max_diversity = np.log2(len(theme_presence)) if len(theme_presence) > 1 else 1
    return diversity / max_diversity if max_diversity > 0 else 0.0

def _has_section(text, keywords):
    """Check if text contains section with given keywords"""
    text_lower = text.lower()
    for keyword in keywords:
        if keyword in text_lower:
            return True
    return False

def _analyze_timeline_detail(text):
    """Analyze the detail level of timeline information"""
    timeline_indicators = [
        'month', 'week', 'year', 'quarter', 'phase', 'stage', 'milestone',
        'deadline', 'schedule', 'gantt', 'timeline', 'duration', 'period'
    ]
    
    temporal_numbers = len(re.findall(r'\b\d+\s*(?:months?|weeks?|years?|days?)\b', text.lower()))
    timeline_keywords = sum(1 for indicator in timeline_indicators if indicator in text.lower())
    
    # Normalize based on document length
    word_count = len(text.split())
    timeline_richness = (temporal_numbers * 2 + timeline_keywords) / max(word_count / 100, 1)
    
    return min(timeline_richness, 1.0)

def _analyze_budget_detail(text):
    """Analyze the detail level of budget information"""
    currency_patterns = [r'\$[\d,]+', r'€[\d,]+', r'£[\d,]+', r'₦[\d,]+']
    budget_keywords = ['budget', 'cost', 'funding', 'expense', 'allocation', 'financial']
    
    currency_mentions = sum(len(re.findall(pattern, text)) for pattern in currency_patterns)
    budget_keyword_count = sum(1 for keyword in budget_keywords if keyword in text.lower())
    
    word_count = len(text.split())
    budget_detail = (currency_mentions * 3 + budget_keyword_count) / max(word_count / 100, 1)
    
    return min(budget_detail, 1.0)

def _count_collaboration_indicators(text):
    """Count indicators of collaboration"""
    collaboration_terms = [
        'collaboration', 'partnership', 'consortium', 'network', 'alliance',
        'cooperative', 'joint', 'shared', 'together', 'multi-institutional'
    ]
    
    text_lower = text.lower()
    count = 0
    for term in collaboration_terms:
        count += len(re.findall(r'\b' + re.escape(term) + r'\b', text_lower))
    
    return count

def _calculate_innovation_score(text):
    """Calculate innovation score based on keywords"""
    innovation_terms = [
        'innovative', 'novel', 'breakthrough', 'cutting-edge', 'pioneering',
        'revolutionary', 'groundbreaking', 'unprecedented', 'transformative',
        'disruptive', 'advanced', 'state-of-the-art', 'emerging', 'new'
    ]
    
    return _calculate_keyword_density(text, innovation_terms)

def _has_pilot_data(text):
    """Check if proposal mentions pilot data or preliminary results"""
    pilot_indicators = [
        'pilot study', 'preliminary data', 'pilot data', 'proof of concept',
        'feasibility study', 'initial results', 'prototype', 'beta test'
    ]
    
    text_lower = text.lower()
    for indicator in pilot_indicators:
        if indicator in text_lower:
            return True
    return False

def _count_statistical_terms(text):
    """Count statistical and analytical terms"""
    statistical_terms = [
        'statistical', 'analysis', 'regression', 'correlation', 'significance',
        'p-value', 'confidence interval', 'standard deviation', 'mean',
        'median', 'sample size', 'hypothesis test', 'anova', 'chi-square'
    ]
    
    text_lower = text.lower()
    count = 0
    for term in statistical_terms:
        count += len(re.findall(r'\b' + re.escape(term) + r'\b', text_lower))
    
    return count

def _assess_evidence_quality(text):
    """Assess the quality of evidence presented"""
    high_quality_evidence = [
        'peer-reviewed', 'published', 'validated', 'replicated', 'meta-analysis',
        'systematic review', 'randomized', 'controlled trial', 'empirical',
        'evidence-based', 'data-driven', 'quantitative', 'rigorous'
    ]
    
    return _calculate_keyword_density(text, high_quality_evidence)

def _calculate_lexical_diversity(words):
    """Calculate lexical diversity (TTR - Type Token Ratio)"""
    if len(words) == 0:
        return 0.0
    
    unique_words = set(word.lower() for word in words if word.isalpha())
    return len(unique_words) / len(words)

def _calculate_technical_term_ratio(words):
    """Calculate ratio of technical terms"""
    # Simple heuristic: words longer than 8 characters are likely technical
    if len(words) == 0:
        return 0.0
    
    technical_words = [word for word in words if len(word) > 8 and word.isalpha()]
    return len(technical_words) / len(words)

def _calculate_passive_voice_ratio(text):
    """Estimate passive voice usage ratio"""
    # Simple pattern matching for common passive voice constructions
    passive_patterns = [
        r'\b(?:was|were|is|are|been|be)\s+\w+ed\b',
        r'\b(?:was|were|is|are|been|be)\s+\w+en\b'
    ]
    
    sentences = sent_tokenize(text)
    if not sentences:
        return 0.0
    
    passive_count = 0
    for pattern in passive_patterns:
        passive_count += len(re.findall(pattern, text, re.IGNORECASE))
    
    return passive_count / len(sentences)

def _count_citations(text):
    """Count citation-like patterns in text"""
    citation_patterns = [
        r'\([^)]*\d{4}[^)]*\)',  # (Author, 2023)
        r'\[\d+\]',              # [1]
        r'\b\w+\s+et\s+al\.',    # Smith et al.
        r'\(\d{4}\)'             # (2023)
    ]
    
    citation_count = 0
    for pattern in citation_patterns:
        citation_count += len(re.findall(pattern, text))
    
    return citation_count

def _analyze_citation_recency(text):
    """Analyze recency of citations"""
    current_year = 2024
    year_pattern = r'\b(20\d{2})\b'
    years = [int(match) for match in re.findall(year_pattern, text)]
    
    if not years:
        return 0.5  # Default value
    
    recent_years = [year for year in years if current_year - year <= 5]
    return len(recent_years) / len(years) if years else 0.0

def _calculate_structure_score(features):
    """Calculate overall structure score"""
    structure_components = [
        features.get('has_abstract', 0) * 0.15,
        features.get('has_methodology', 0) * 0.20,
        features.get('has_literature_review', 0) * 0.10,
        features.get('has_evaluation_plan', 0) * 0.15,
        features.get('has_timeline', 0) * 0.15,
        features.get('has_budget', 0) * 0.15,
        features.get('has_team_info', 0) * 0.10,
        features.get('has_references', 0) * 0.10
    ]
    
    return sum(structure_components)

def _calculate_content_quality_score(features):
    """Calculate overall content quality score"""
    quality_components = [
        min(features.get('methodology_density', 0) / 4, 1) * 0.25,
        min(features.get('impact_density', 0) / 4, 1) * 0.20,
        features.get('evidence_quality', 0) / 100 * 0.15,
        features.get('confidence_score', 0) / 100 * 0.15,
        min(features.get('funder_alignment_score', 0) / 10, 1) * 0.25
    ]
    
    return sum(quality_components)

def _calculate_presentation_quality(features):
    """Calculate presentation quality score"""
    readability_score = min(features.get('flesch_reading_ease', 50) / 70, 1)
    structure_score = features.get('overall_structure_score', 0)
    
    presentation_components = [
        readability_score * 0.4,
        structure_score * 0.3,
        min(features.get('heading_count', 0) / 10, 1) * 0.15,
        min(features.get('figure_count', 0) / 5, 1) * 0.15
    ]
    
    return sum(presentation_components)

def analyze_feature_importance(features):
    """
    Analyze and rank feature importance for funding prediction
    
    Args:
        features (dict): Dictionary of extracted features
    
    Returns:
        list: List of (feature_name, importance_score) tuples sorted by importance
    """
    
    # Define feature importance weights based on grant evaluation criteria
    importance_weights = {
        'funder_alignment_score': 0.15,
        'methodology_density': 0.12,
        'impact_density': 0.11,
        'overall_structure_score': 0.10,
        'confidence_score': 0.09,
        'content_quality_score': 0.08,
        'past_success_rate': 0.07,
        'has_methodology': 0.06,
        'evidence_quality': 0.05,
        'innovation_score': 0.05,
        'flesch_reading_ease': 0.04,
        'timeline_richness': 0.04,
        'team_size': 0.04
    }
    
    # Calculate weighted importance scores
    feature_importance = []
    for feature_name, weight in importance_weights.items():
        if feature_name in features:
            # Normalize feature value to 0-1 range for comparison
            if feature_name == 'funder_alignment_score':
                normalized_value = features[feature_name] / 10
            elif feature_name in ['methodology_density', 'impact_density', 'confidence_score']:
                normalized_value = min(features[feature_name] / 5, 1)
            elif feature_name == 'flesch_reading_ease':
                normalized_value = features[feature_name] / 100
            elif feature_name == 'team_size':
                normalized_value = min(features[feature_name] / 15, 1)
            else:
                normalized_value = features[feature_name]
            
            importance_score = normalized_value * weight
            feature_importance.append((feature_name, importance_score))
    
    # Sort by importance score
    feature_importance.sort(key=lambda x: x[1], reverse=True)
    
    return feature_importance

# Testing function
if __name__ == "__main__":
    # Test the feature extraction
    sample_text = """
    Abstract: This research proposal outlines an innovative methodology for developing
    an AI-powered grant management system for higher education institutions.
    
    Methodology: We propose a mixed-methods approach combining quantitative analysis
    and qualitative user studies. Our systematic methodology includes literature review,
    system design, implementation, and comprehensive evaluation.
    
    Expected Impact: The project will significantly improve grant processing efficiency
    by 50% and enhance transparency in funding allocation. The transformative impact
    will benefit thousands of researchers and students.
    
    Timeline: The 24-month project includes six phases with clear milestones.
    Phase 1 (Months 1-4): Literature review and requirements analysis
    Phase 2 (Months 5-8): System design and prototyping
    
    Budget: Total funding requested: $500,000 over 24 months.
    Personnel costs: $300,000, Equipment: $100,000, Travel: $50,000
    
    Team: Our multidisciplinary team of 8 researchers includes experts in AI,
    software engineering, and education technology with proven track records.
    
    References: Based on peer-reviewed publications from 2020-2024, including
    systematic reviews and empirical studies.
    """
    
    features = extract_advanced_features(sample_text, "tetfund", 0.8, 8, 4)
    
    print("Extracted Features:")
    for key, value in sorted(features.items()):
        print(f"  {key}: {value}")
    
    print("\nFeature Importance Analysis:")
    importance = analyze_feature_importance(features)
    for feature, score in importance[:10]:
        print(f"  {feature}: {score:.4f}")