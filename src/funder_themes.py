# src/funder_themes.py
"""
Comprehensive funder theme definitions and keyword mappings for grant proposal analysis.
This module contains detailed theme configurations for different funding agencies.
"""

# Core funder themes with weighted keywords
FUNDER_THEMES = {
    "tetfund": {
        # Primary education themes
        "tertiary_education": 10.0,
        "higher_education": 9.0,
        "university": 8.0,
        "research": 9.0,
        "academic": 7.0,
        
        # Infrastructure and capacity
        "infrastructure": 8.5,
        "capacity_building": 8.0,
        "institutional_development": 7.5,
        "equipment": 7.0,
        "facilities": 7.0,
        
        # Educational quality
        "quality_assurance": 7.5,
        "curriculum": 7.0,
        "teaching": 8.0,
        "learning": 8.0,
        "pedagogy": 6.5,
        "assessment": 6.0,
        
        # Research and innovation
        "innovation": 7.0,
        "technology": 7.5,
        "digitization": 6.5,
        "modernization": 6.0,
        
        # Human development
        "staff_development": 7.5,
        "training": 8.0,
        "professional_development": 7.0,
        "scholarship": 7.0,
        "fellowship": 6.5,
        
        # Nigerian context
        "nigerian": 6.0,
        "local": 5.5,
        "community": 6.0,
        "sustainable": 7.0,
        "development": 7.5
    },
    
    "nsf": {
        # Core scientific research
        "research": 10.0,
        "scientific": 9.0,
        "investigation": 8.0,
        "discovery": 8.5,
        "fundamental": 8.0,
        
        # Methodology and rigor
        "methodology": 8.5,
        "experimental": 8.0,
        "empirical": 7.5,
        "quantitative": 7.0,
        "statistical": 7.0,
        "hypothesis": 7.5,
        "validation": 7.0,
        
        # Innovation and impact
        "innovation": 8.5,
        "breakthrough": 7.5,
        "transformative": 8.0,
        "novel": 7.0,
        "cutting_edge": 7.0,
        
        # STEM disciplines
        "science": 9.0,
        "technology": 8.0,
        "engineering": 8.5,
        "mathematics": 8.0,
        "computational": 7.0,
        "theoretical": 7.0,
        
        # Collaboration and broader impacts
        "collaboration": 7.5,
        "interdisciplinary": 8.0,
        "broader_impacts": 8.5,
        "education": 7.0,
        "outreach": 6.5,
        "diversity": 7.0,
        
        # Excellence indicators
        "excellence": 8.0,
        "merit": 7.5,
        "significance": 8.0,
        "intellectual_merit": 9.0
    },
    
    "nih": {
        # Health and biomedical focus
        "health": 10.0,
        "biomedical": 9.0,
        "medical": 9.0,
        "clinical": 8.5,
        "therapeutic": 8.0,
        
        # Disease and conditions
        "disease": 8.5,
        "disorder": 7.5,
        "pathology": 7.0,
        "syndrome": 6.5,
        "condition": 7.0,
        
        # Research approaches
        "translational": 9.0,
        "basic_research": 8.0,
        "applied_research": 8.0,
        "epidemiological": 7.5,
        "longitudinal": 7.0,
        
        # Patient focus
        "patient": 9.0,
        "human_subjects": 8.0,
        "clinical_trial": 8.5,
        "intervention": 8.0,
        "treatment": 8.5,
        "therapy": 8.0,
        "prevention": 8.0,
        
        # Biological systems
        "molecular": 7.0,
        "cellular": 7.0,
        "genetic": 7.5,
        "genomic": 7.5,
        "biochemical": 6.5,
        
        # Health outcomes
        "outcome": 8.0,
        "efficacy": 7.5,
        "safety": 8.0,
        "quality_of_life": 7.5,
        "mortality": 7.0,
        "morbidity": 7.0,
        
        # Public health
        "public_health": 8.0,
        "population": 7.5,
        "community_health": 7.0,
        "healthcare_delivery": 7.0
    },
    
    "european_commission": {
        # Excellence and innovation
        "excellence": 9.5,
        "innovation": 9.5,
        "breakthrough": 8.0,
        "cutting_edge": 8.0,
        "frontier": 8.5,
        
        # European integration
        "european": 9.0,
        "transnational": 8.5,
        "cross_border": 7.5,
        "integration": 7.5,
        "collaboration": 8.5,
        "consortium": 8.0,
        "partnership": 8.0,
        
        # Impact and transformation
        "impact": 9.5,
        "transformation": 8.5,
        "societal": 8.5,
        "economic": 8.0,
        "competitive": 7.5,
        "competitiveness": 7.5,
        
        # Sustainability and responsibility
        "sustainability": 9.0,
        "sustainable": 8.5,
        "responsible": 7.5,
        "ethical": 7.0,
        "green": 7.0,
        "circular": 6.5,
        
        # Knowledge and mobility
        "knowledge": 8.0,
        "mobility": 8.0,
        "exchange": 7.5,
        "network": 7.5,
        "dissemination": 8.0,
        "exploitation": 7.5,
        
        # Technology and digitalization
        "digital": 8.0,
        "digitalization": 7.5,
        "artificial_intelligence": 7.5,
        "technology_transfer": 7.0,
        
        # Social challenges
        "challenge": 8.0,
        "solution": 7.5,
        "address": 7.0,
        "tackle": 6.5
    },
    
    "general": {
        # Universal research themes
        "objective": 8.0,
        "research": 8.5,
        "methodology": 9.0,
        "approach": 7.5,
        "method": 7.5,
        
        # Impact and significance
        "impact": 9.0,
        "significance": 8.0,
        "importance": 7.5,
        "benefit": 7.5,
        "value": 7.0,
        
        # Innovation and novelty
        "innovation": 8.0,
        "innovative": 7.5,
        "novel": 7.5,
        "new": 6.5,
        "original": 7.0,
        
        # Project management
        "timeline": 7.0,
        "milestone": 7.0,
        "deliverable": 7.5,
        "outcome": 8.0,
        "output": 6.5,
        
        # Collaboration and capacity
        "collaboration": 7.5,
        "partnership": 7.0,
        "capacity": 7.0,
        "team": 6.5,
        "expertise": 7.0,
        
        # Evaluation and sustainability
        "evaluation": 8.0,
        "assessment": 7.0,
        "monitoring": 6.5,
        "sustainability": 8.0,
        "sustainable": 7.5,
        
        # Knowledge and dissemination
        "knowledge": 7.5,
        "dissemination": 7.5,
        "publication": 6.5,
        "conference": 6.0,
        "training": 7.0,
        
        # Community and stakeholders
        "community": 7.0,
        "stakeholder": 7.5,
        "engagement": 7.0,
        "participation": 6.5
    }
}

# Sector-specific themes for fine-tuning
SECTOR_THEMES = {
    "education": [
        "curriculum", "pedagogy", "learning_outcomes", "student_engagement",
        "educational_technology", "assessment", "accreditation", "quality_assurance"
    ],
    
    "health": [
        "clinical_trials", "patient_outcomes", "healthcare_delivery", "prevention",
        "diagnosis", "treatment", "public_health", "epidemiology"
    ],
    
    "technology": [
        "artificial_intelligence", "machine_learning", "digitalization",
        "automation", "cybersecurity", "data_science", "innovation"
    ],
    
    "environment": [
        "climate_change", "sustainability", "renewable_energy", "conservation",
        "biodiversity", "ecosystem", "environmental_protection"
    ],
    
    "social_sciences": [
        "social_impact", "community_development", "policy", "governance",
        "cultural_studies", "behavioral_research", "social_innovation"
    ]
}

# Risk keywords that might negatively impact funding probability
RISK_KEYWORDS = {
    "high_risk": [
        "unprecedented", "unproven", "experimental", "speculative", "ambitious",
        "challenging", "complex", "uncertain", "risky", "novel_approach"
    ],
    
    "resource_intensive": [
        "expensive", "costly", "resource_intensive", "high_budget", "extensive",
        "large_scale", "comprehensive", "substantial_investment"
    ],
    
    "time_sensitive": [
        "tight_timeline", "urgent", "time_critical", "deadline", "pressure",
        "limited_time", "accelerated", "fast_track"
    ],
    
    "dependency": [
        "dependent", "relies_on", "contingent", "subject_to", "assumes",
        "requires", "conditional", "depends"
    ]
}

# Positive indicators that boost funding probability
STRENGTH_KEYWORDS = {
    "proven_track_record": [
        "proven", "established", "demonstrated", "validated", "successful",
        "track_record", "experience", "expertise", "published", "peer_reviewed"
    ],
    
    "strong_methodology": [
        "rigorous", "systematic", "comprehensive", "robust", "well_designed",
        "evidence_based", "data_driven", "statistical", "controlled", "validated"
    ],
    
    "clear_impact": [
        "significant_impact", "transformative", "breakthrough", "advancement",
        "contribution", "difference", "improvement", "benefit", "value_added"
    ],
    
    "collaboration": [
        "collaborative", "partnership", "consortium", "network", "multidisciplinary",
        "interdisciplinary", "team", "joint", "cooperative", "shared"
    ]
}

def get_theme_keywords(funder, category=None):
    """
    Get theme keywords for specific funder and category
    
    Args:
        funder (str): Funder identifier
        category (str): Optional category filter
        
    Returns:
        dict: Theme keywords with weights
    """
    if funder not in FUNDER_THEMES:
        funder = "general"
    
    themes = FUNDER_THEMES[funder]
    
    if category and category in SECTOR_THEMES:
        # Filter themes based on sector
        sector_keywords = SECTOR_THEMES[category]
        filtered_themes = {k: v for k, v in themes.items() 
                          if any(sector_key in k for sector_key in sector_keywords)}
        return filtered_themes if filtered_themes else themes
    
    return themes

def calculate_theme_alignment_score(text, funder, category=None):
    """
    Calculate theme alignment score for given text and funder
    
    Args:
        text (str): Text to analyze
        funder (str): Target funder
        category (str): Optional sector category
        
    Returns:
        float: Alignment score (0-10)
    """
    theme_keywords = get_theme_keywords(funder, category)
    text_lower = text.lower()
    
    total_score = 0
    max_possible_score = 0
    
    for keyword, weight in theme_keywords.items():
        keyword_clean = keyword.replace('_', ' ')
        
        # Count occurrences with word boundaries
        import re
        pattern = r'\b' + re.escape(keyword_clean) + r'\b'
        matches = len(re.findall(pattern, text_lower))
        
        if matches > 0:
            # Apply diminishing returns for multiple mentions
            normalized_matches = min(matches, 3) / 3.0
            total_score += normalized_matches * weight
        
        max_possible_score += weight
    
    # Normalize to 0-10 scale
    if max_possible_score > 0:
        return (total_score / max_possible_score) * 10
    else:
        return 0.0

def get_missing_themes(text, funder, threshold=0.1):
    """
    Identify important themes missing from the text
    
    Args:
        text (str): Text to analyze
        funder (str): Target funder
        threshold (float): Minimum weight threshold for important themes
        
    Returns:
        list: List of missing important themes
    """
    theme_keywords = get_theme_keywords(funder)
    text_lower = text.lower()
    
    missing_themes = []
    
    for keyword, weight in theme_keywords.items():
        if weight >= threshold * 10:  # Scale threshold to weight range
            keyword_clean = keyword.replace('_', ' ')
            
            # Check if theme is present
            import re
            pattern = r'\b' + re.escape(keyword_clean) + r'\b'
            if not re.search(pattern, text_lower):
                missing_themes.append((keyword_clean, weight))
    
    # Sort by importance (weight)
    missing_themes.sort(key=lambda x: x[1], reverse=True)
    
    return missing_themes[:10]  # Return top 10 missing themes

def assess_risk_indicators(text):
    """
    Assess risk level based on risk keywords in text
    
    Args:
        text (str): Text to analyze
        
    Returns:
        dict: Risk assessment with scores by category
    """
    text_lower = text.lower()
    risk_scores = {}
    
    for risk_category, keywords in RISK_KEYWORDS.items():
        score = 0
        matched_keywords = []
        
        for keyword in keywords:
            keyword_clean = keyword.replace('_', ' ')
            import re
            pattern = r'\b' + re.escape(keyword_clean) + r'\b'
            matches = len(re.findall(pattern, text_lower))
            
            if matches > 0:
                score += matches
                matched_keywords.append(keyword_clean)
        
        risk_scores[risk_category] = {
            'score': score,
            'matched_keywords': matched_keywords,
            'level': 'High' if score > 5 else 'Medium' if score > 2 else 'Low'
        }
    
    return risk_scores

def assess_strength_indicators(text):
    """
    Assess strength level based on positive keywords in text
    
    Args:
        text (str): Text to analyze
        
    Returns:
        dict: Strength assessment with scores by category
    """
    text_lower = text.lower()
    strength_scores = {}
    
    for strength_category, keywords in STRENGTH_KEYWORDS.items():
        score = 0
        matched_keywords = []
        
        for keyword in keywords:
            keyword_clean = keyword.replace('_', ' ')
            import re
            pattern = r'\b' + re.escape(keyword_clean) + r'\b'
            matches = len(re.findall(pattern, text_lower))
            
            if matches > 0:
                score += matches
                matched_keywords.append(keyword_clean)
        
        strength_scores[strength_category] = {
            'score': score,
            'matched_keywords': matched_keywords,
            'level': 'Excellent' if score > 8 else 'Good' if score > 4 else 'Fair' if score > 1 else 'Poor'
        }
    
    return strength_scores

def get_funder_priorities(funder):
    """
    Get top priority themes for a specific funder
    
    Args:
        funder (str): Funder identifier
        
    Returns:
        list: List of (theme, weight) tuples sorted by priority
    """
    if funder not in FUNDER_THEMES:
        funder = "general"
    
    themes = FUNDER_THEMES[funder]
    priorities = sorted(themes.items(), key=lambda x: x[1], reverse=True)
    
    return priorities[:15]  # Top 15 priorities

def generate_theme_recommendations(text, funder, max_recommendations=10):
    """
    Generate specific recommendations for improving theme alignment
    
    Args:
        text (str): Text to analyze
        funder (str): Target funder
        max_recommendations (int): Maximum number of recommendations
        
    Returns:
        list: List of recommendation strings
    """
    missing_themes = get_missing_themes(text, funder, threshold=0.7)
    priorities = get_funder_priorities(funder)
    
    recommendations = []
    
    # High-priority missing themes
    high_priority_missing = [theme for theme, weight in missing_themes if weight > 8.0]
    
    if high_priority_missing:
        recommendations.append(
            f"🎯 CRITICAL: Add content addressing key {funder.upper()} priorities: "
            f"{', '.join(high_priority_missing[:3])}"
        )
    
    # Specific recommendations by funder type
    if funder == "tetfund":
        if not any(term in text.lower() for term in ["infrastructure", "capacity"]):
            recommendations.append(
                "🏗️ Include infrastructure development and capacity building elements"
            )
        if not any(term in text.lower() for term in ["nigerian", "local", "community"]):
            recommendations.append(
                "🇳🇬 Emphasize Nigerian context and local community impact"
            )
        if text.lower().count("research") < 3:
            recommendations.append(
                "🔬 Strengthen research methodology and approach descriptions"
            )
    
    elif funder == "nsf":
        if not any(term in text.lower() for term in ["broader impacts", "education", "outreach"]):
            recommendations.append(
                "🌟 Add stronger broader impacts section addressing education and outreach"
            )
        if not any(term in text.lower() for term in ["interdisciplinary", "collaboration"]):
            recommendations.append(
                "🤝 Emphasize interdisciplinary collaboration aspects"
            )
    
    elif funder == "nih":
        if not any(term in text.lower() for term in ["translational", "clinical"]):
            recommendations.append(
                "🏥 Strengthen translational and clinical relevance"
            )
        if not any(term in text.lower() for term in ["patient", "health outcomes"]):
            recommendations.append(
                "👥 Add clearer patient impact and health outcome measures"
            )
    
    elif funder == "european_commission":
        if not any(term in text.lower() for term in ["european", "transnational"]):
            recommendations.append(
                "🇪🇺 Emphasize European dimension and transnational collaboration"
            )
        if not any(term in text.lower() for term in ["sustainability", "societal"]):
            recommendations.append(
                "🌱 Strengthen sustainability and societal impact elements"
            )
    
    # General recommendations based on missing themes
    medium_priority_missing = [theme for theme, weight in missing_themes if 6.0 <= weight < 8.0]
    
    if medium_priority_missing:
        recommendations.append(
            f"📋 Consider incorporating: {', '.join(medium_priority_missing[:3])}"
        )
    
    # Risk mitigation recommendations
    risk_assessment = assess_risk_indicators(text)
    high_risk_categories = [cat for cat, data in risk_assessment.items() if data['level'] == 'High']
    
    if high_risk_categories:
        recommendations.append(
            f"⚠️ Address high-risk areas: {', '.join(high_risk_categories)}"
        )
    
    return recommendations[:max_recommendations]

def compare_funder_alignment(text, funders=None):
    """
    Compare alignment scores across multiple funders
    
    Args:
        text (str): Text to analyze
        funders (list): List of funder identifiers (default: all)
        
    Returns:
        dict: Alignment scores by funder
    """
    if funders is None:
        funders = list(FUNDER_THEMES.keys())
    
    alignment_scores = {}
    
    for funder in funders:
        score = calculate_theme_alignment_score(text, funder)
        alignment_scores[funder] = {
            'score': score,
            'rank': None,  # Will be filled after sorting
            'recommendations': generate_theme_recommendations(text, funder, 3)
        }
    
    # Add rankings
    sorted_funders = sorted(alignment_scores.items(), key=lambda x: x[1]['score'], reverse=True)
    
    for i, (funder, data) in enumerate(sorted_funders):
        alignment_scores[funder]['rank'] = i + 1
    
    return alignment_scores

def get_theme_coverage_report(text, funder):
    """
    Generate comprehensive theme coverage report
    
    Args:
        text (str): Text to analyze
        funder (str): Target funder
        
    Returns:
        dict: Detailed coverage report
    """
    theme_keywords = get_theme_keywords(funder)
    text_lower = text.lower()
    
    coverage_report = {
        'overall_score': calculate_theme_alignment_score(text, funder),
        'theme_coverage': {},
        'missing_themes': get_missing_themes(text, funder),
        'risk_assessment': assess_risk_indicators(text),
        'strength_assessment': assess_strength_indicators(text),
        'recommendations': generate_theme_recommendations(text, funder)
    }
    
    # Detailed theme coverage
    for theme, weight in theme_keywords.items():
        theme_clean = theme.replace('_', ' ')
        
        import re
        pattern = r'\b' + re.escape(theme_clean) + r'\b'
        matches = len(re.findall(pattern, text_lower))
        
        coverage_score = min(matches / 2.0, 1.0) * 100  # Normalize to percentage
        
        coverage_report['theme_coverage'][theme] = {
            'weight': weight,
            'mentions': matches,
            'coverage_score': coverage_score,
            'status': 'Excellent' if coverage_score > 80 else 
                     'Good' if coverage_score > 50 else 
                     'Fair' if coverage_score > 20 else 'Poor'
        }
    
    return coverage_report

# Example usage and testing
if __name__ == "__main__":
    # Test the theme analysis functions
    sample_text = """
    This research proposal focuses on developing innovative educational technology solutions
    for tertiary education institutions in Nigeria. Our methodology involves systematic
    research approaches using proven techniques. The project aims to have significant
    impact on higher education quality and student learning outcomes. We propose
    sustainable infrastructure development with strong community engagement and
    capacity building elements. The research team has demonstrated expertise and
    established track record in educational innovation and technology transfer.
    """
    
    print("=== Theme Analysis Test ===")
    
    # Test theme alignment for different funders
    for funder in ["tetfund", "nsf", "general"]:
        score = calculate_theme_alignment_score(sample_text, funder)
        print(f"\n{funder.upper()} Alignment Score: {score:.2f}/10")
        
        # Get top missing themes
        missing = get_missing_themes(sample_text, funder)[:3]
        if missing:
            print(f"Top Missing Themes: {[theme for theme, weight in missing]}")
        
        # Get recommendations
        recommendations = generate_theme_recommendations(sample_text, funder, 3)
        print(f"Recommendations:")
        for rec in recommendations:
            print(f"  - {rec}")
    
    print("\n=== Risk Assessment ===")
    risks = assess_risk_indicators(sample_text)
    for category, data in risks.items():
        if data['score'] > 0:
            print(f"{category}: {data['level']} (Score: {data['score']})")
    
    print("\n=== Strength Assessment ===")
    strengths = assess_strength_indicators(sample_text)
    for category, data in strengths.items():
        if data['score'] > 0:
            print(f"{category}: {data['level']} (Score: {data['score']})")