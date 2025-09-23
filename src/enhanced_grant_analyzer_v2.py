# src/enhanced_grant_analyzer_v2.py
import re
import numpy as np
from collections import Counter
import textstat
from datetime import datetime
import json

class EnhancedGrantAnalyzer:
    """
    Advanced grant proposal analyzer with AI-powered feedback generation
    and intelligent content suggestions
    """
    
    def __init__(self):
        self.improvement_templates = self._load_improvement_templates()
        self.section_analyzers = {
            'abstract': self._analyze_abstract,
            'methodology': self._analyze_methodology,
            'impact': self._analyze_impact,
            'budget': self._analyze_budget,
            'timeline': self._analyze_timeline,
            'team': self._analyze_team
        }
    
    def analyze_proposal_comprehensive(self, text, funder_theme="general", 
                                     past_success=0.7, team_size=5, infra_score=4):
        """
        Perform comprehensive analysis with AI-generated suggestions
        """
        analysis_result = {
            'timestamp': datetime.now().isoformat(),
            'overall_score': 0,
            'section_analysis': {},
            'improvement_suggestions': [],
            'rewrite_examples': [],
            'competitive_analysis': {},
            'funding_probability': 0,
            'detailed_feedback': {}
        }
        
        # Extract sections
        sections = self._extract_sections(text)
        
        # Analyze each section
        total_section_scores = []
        for section_name, section_text in sections.items():
            if section_name in self.section_analyzers:
                section_result = self.section_analyzers[section_name](section_text, funder_theme)
                analysis_result['section_analysis'][section_name] = section_result
                total_section_scores.append(section_result['score'])
        
        # Calculate overall score
        if total_section_scores:
            analysis_result['overall_score'] = np.mean(total_section_scores)
        
        # Generate AI-powered suggestions
        analysis_result['improvement_suggestions'] = self._generate_smart_suggestions(
            sections, funder_theme, analysis_result['overall_score']
        )
        
        # Generate rewrite examples
        analysis_result['rewrite_examples'] = self._generate_rewrite_examples(sections)
        
        # Competitive benchmarking
        analysis_result['competitive_analysis'] = self._benchmark_against_successful_proposals(
            text, funder_theme
        )
        
        # Funding probability with confidence intervals
        analysis_result['funding_probability'] = self._calculate_funding_probability_with_confidence(
            analysis_result['overall_score'], funder_theme, past_success, team_size, infra_score
        )
        
        return analysis_result
    
    def _extract_sections(self, text):
        """
        Intelligently extract key sections from proposal text
        """
        sections = {}
        text_lower = text.lower()
        
        # Define section patterns
        section_patterns = {
            'abstract': [
                r'abstract[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'executive summary[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'summary[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)'
            ],
            'methodology': [
                r'methodology[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'methods?[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'approach[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)'
            ],
            'impact': [
                r'impact[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'outcomes?[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'expected results[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)'
            ],
            'budget': [
                r'budget[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'costs?[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'financial[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)'
            ],
            'timeline': [
                r'timeline[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'schedule[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'project plan[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)'
            ],
            'team': [
                r'team[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'personnel[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)',
                r'investigators?[:\s]+(.*?)(?=\n[a-zA-Z\s]*:|\n\n|\Z)'
            ]
        }
        
        for section, patterns in section_patterns.items():
            for pattern in patterns:
                match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
                if match:
                    sections[section] = match.group(1).strip()
                    break
            
            # Fallback: look for section content without explicit headers
            if section not in sections:
                sections[section] = self._extract_implicit_section(text, section)
        
        return sections
    
    def _extract_implicit_section(self, text, section_type):
        """
        Extract section content when explicit headers aren't present
        """
        if section_type == 'methodology':
            # Look for methodology-related keywords and surrounding context
            method_keywords = ['approach', 'method', 'technique', 'procedure', 'design', 'framework']
            return self._extract_context_around_keywords(text, method_keywords, window_size=200)
        
        elif section_type == 'impact':
            impact_keywords = ['impact', 'outcome', 'result', 'benefit', 'effect', 'significance']
            return self._extract_context_around_keywords(text, impact_keywords, window_size=200)
        
        # Add more implicit extraction rules as needed
        return ""
    
    def _extract_context_around_keywords(self, text, keywords, window_size=200):
        """
        Extract text context around important keywords
        """
        contexts = []
        for keyword in keywords:
            pattern = r'\b' + re.escape(keyword) + r'\b'
            matches = list(re.finditer(pattern, text, re.IGNORECASE))
            
            for match in matches:
                start = max(0, match.start() - window_size)
                end = min(len(text), match.end() + window_size)
                context = text[start:end].strip()
                contexts.append(context)
        
        # Return the longest context found
        return max(contexts, key=len) if contexts else ""
    
    def _analyze_abstract(self, text, funder_theme):
        """
        Analyze abstract/summary section
        """
        if not text:
            return {
                'score': 0,
                'issues': ['Missing abstract/summary section'],
                'suggestions': ['Add a compelling abstract that summarizes your key objectives, methodology, and expected impact']
            }
        
        score = 50  # Base score
        issues = []
        suggestions = []
        
        # Length check
        word_count = len(text.split())
        if word_count < 100:
            score -= 20
            issues.append(f"Abstract too short ({word_count} words)")
            suggestions.append("Expand abstract to 150-250 words covering objectives, methods, and impact")
        elif word_count > 300:
            score -= 10
            issues.append(f"Abstract too long ({word_count} words)")
            suggestions.append("Condense abstract to focus on most critical elements")
        else:
            score += 10
        
        # Check for key elements
        key_elements = {
            'objectives': ['objective', 'goal', 'aim', 'purpose'],
            'methodology': ['method', 'approach', 'technique', 'design'],
            'impact': ['impact', 'outcome', 'result', 'benefit']
        }
        
        missing_elements = []
        for element, keywords in key_elements.items():
            if not any(keyword in text.lower() for keyword in keywords):
                missing_elements.append(element)
                score -= 15
        
        if missing_elements:
            issues.append(f"Missing key elements: {', '.join(missing_elements)}")
            suggestions.append(f"Include clear statements about {', '.join(missing_elements)}")
        
        # Clarity and engagement
        if textstat.flesch_reading_ease(text) < 50:
            score -= 10
            issues.append("Abstract difficult to read")
            suggestions.append("Simplify language and use shorter sentences for better clarity")
        
        return {
            'score': max(0, min(100, score)),
            'word_count': word_count,
            'issues': issues,
            'suggestions': suggestions,
            'key_phrases': self._extract_key_phrases(text)
        }
    
    def _analyze_methodology(self, text, funder_theme):
        """
        Analyze methodology section with specific focus areas
        """
        if not text:
            return {
                'score': 0,
                'issues': ['Missing methodology section'],
                'suggestions': ['Add detailed methodology explaining your research approach and methods']
            }
        
        score = 50
        issues = []
        suggestions = []
        
        # Check for methodological rigor indicators
        rigor_indicators = {
            'systematic': ['systematic', 'structured', 'rigorous', 'comprehensive'],
            'validation': ['validate', 'verify', 'test', 'evaluate', 'assess'],
            'controls': ['control', 'baseline', 'comparison', 'benchmark'],
            'replication': ['replicate', 'reproduce', 'repeat', 'confirm']
        }
        
        present_indicators = []
        for category, indicators in rigor_indicators.items():
            if any(indicator in text.lower() for indicator in indicators):
                present_indicators.append(category)
                score += 8
        
        missing_rigor = set(rigor_indicators.keys()) - set(present_indicators)
        if missing_rigor:
            issues.append(f"Weak methodological rigor: missing {', '.join(missing_rigor)}")
            suggestions.append("Strengthen methodology with systematic approaches and validation methods")
        
        # Check for specific research elements
        research_elements = {
            'data_collection': ['data collection', 'survey', 'interview', 'observation', 'measurement'],
            'analysis_plan': ['analysis', 'statistical', 'qualitative', 'quantitative', 'modeling'],
            'timeline': ['phase', 'stage', 'step', 'timeline', 'schedule'],
            'ethics': ['ethics', 'IRB', 'consent', 'approval', 'ethical']
        }
        
        for element, keywords in research_elements.items():
            if not any(keyword in text.lower() for keyword in keywords):
                score -= 10
                issues.append(f"Missing {element.replace('_', ' ')} details")
        
        # Funder-specific methodology requirements
        if funder_theme == 'nih':
            clinical_terms = ['clinical', 'patient', 'trial', 'intervention', 'therapeutic']
            if not any(term in text.lower() for term in clinical_terms):
                score -= 15
                suggestions.append("For NIH proposals, emphasize clinical relevance and patient impact")
        
        elif funder_theme == 'nsf':
            innovation_terms = ['innovative', 'novel', 'breakthrough', 'cutting-edge']
            if not any(term in text.lower() for term in innovation_terms):
                score -= 10
                suggestions.append("For NSF proposals, emphasize innovative aspects of your methodology")
        
        return {
            'score': max(0, min(100, score)),
            'issues': issues,
            'suggestions': suggestions,
            'rigor_indicators': present_indicators,
            'methodology_type': self._classify_methodology_type(text)
        }
    
    def _analyze_impact(self, text, funder_theme):
        """
        Analyze impact section for clarity and persuasiveness
        """
        if not text:
            return {
                'score': 0,
                'issues': ['Missing impact section'],
                'suggestions': ['Add detailed impact section explaining expected outcomes and benefits']
            }
        
        score = 50
        issues = []
        suggestions = []
        
        # Check for impact dimensions
        impact_dimensions = {
            'scientific': ['knowledge', 'understanding', 'discovery', 'advancement'],
            'societal': ['society', 'community', 'public', 'social benefit'],
            'economic': ['economic', 'cost', 'efficiency', 'commercial', 'market'],
            'educational': ['education', 'training', 'learning', 'student', 'curriculum']
        }
        
        present_dimensions = []
        for dimension, keywords in impact_dimensions.items():
            if any(keyword in text.lower() for keyword in keywords):
                present_dimensions.append(dimension)
                score += 10
        
        if len(present_dimensions) < 2:
            issues.append("Narrow impact scope - consider broader implications")
            suggestions.append("Expand impact discussion to include multiple dimensions (scientific, societal, economic)")
        
        # Check for quantifiable outcomes
        has_quantifiable = bool(re.search(r'\d+%|\d+\s*(fold|times)|increase.*\d+|reduce.*\d+', text))
        if has_quantifiable:
            score += 15
        else:
            issues.append("Lacks quantifiable impact measures")
            suggestions.append("Include specific, measurable outcomes (e.g., '30% improvement', '500 beneficiaries')")
        
        # Check for timeline of impact
        temporal_impact = any(term in text.lower() for term in ['short-term', 'long-term', 'immediate', 'future'])
        if not temporal_impact:
            issues.append("No clear timeline for impact realization")
            suggestions.append("Specify when impacts will be realized (immediate, 1-year, 5-year)")
        
        return {
            'score': max(0, min(100, score)),
            'issues': issues,
            'suggestions': suggestions,
            'impact_dimensions': present_dimensions,
            'has_quantifiable_outcomes': has_quantifiable
        }
    
    def _analyze_budget(self, text, funder_theme):
        """
        Analyze budget section for completeness and justification
        """
        if not text:
            return {
                'score': 30,  # Some proposals may not require detailed budgets
                'issues': ['Budget section not clearly identified'],
                'suggestions': ['Consider adding budget overview or cost estimates']
            }
        
        score = 50
        issues = []
        suggestions = []
        
        # Check for budget categories
        budget_categories = {
            'personnel': ['salary', 'wages', 'personnel', 'staff', 'investigator'],
            'equipment': ['equipment', 'instrument', 'hardware', 'software'],
            'travel': ['travel', 'conference', 'meeting', 'transportation'],
            'supplies': ['supplies', 'materials', 'consumables'],
            'indirect': ['indirect', 'overhead', 'facilities']
        }
        
        present_categories = []
        for category, keywords in budget_categories.items():
            if any(keyword in text.lower() for keyword in keywords):
                present_categories.append(category)
                score += 8
        
        if len(present_categories) < 3:
            issues.append("Incomplete budget categories")
            suggestions.append("Include major budget categories: personnel, equipment, supplies, travel")
        
        # Check for cost justification
        justification_terms = ['justify', 'necessary', 'essential', 'required', 'critical']
        if not any(term in text.lower() for term in justification_terms):
            issues.append("Lacks budget justification")
            suggestions.append("Justify major budget items and their necessity for project success")
        
        # Look for specific dollar amounts
        currency_pattern = r'[$£€¥₹]\s*[\d,]+|[\d,]+\s*(?:dollars|USD|GBP|EUR)'
        has_amounts = bool(re.search(currency_pattern, text))
        if has_amounts:
            score += 15
        else:
            suggestions.append("Consider including specific cost estimates where appropriate")
        
        return {
            'score': max(0, min(100, score)),
            'issues': issues,
            'suggestions': suggestions,
            'budget_categories': present_categories,
            'has_specific_amounts': has_amounts
        }
    
    def _analyze_timeline(self, text, funder_theme):
        """
        Analyze timeline/schedule section
        """
        if not text:
            return {
                'score': 20,
                'issues': ['Timeline section not clearly identified'],
                'suggestions': ['Add detailed project timeline with milestones and deliverables']
            }
        
        score = 50
        issues = []
        suggestions = []
        
        # Check for temporal indicators
        temporal_patterns = [
            r'\b(?:month|week|year|quarter)\s*\d+',
            r'\d+\s*(?:months|weeks|years|quarters)',
            r'phase\s*\d+',
            r'year\s*[12345]'
        ]
        
        temporal_matches = sum(len(re.findall(pattern, text, re.IGNORECASE)) for pattern in temporal_patterns)
        
        if temporal_matches > 5:
            score += 20
        elif temporal_matches > 2:
            score += 10
        else:
            issues.append("Vague timeline with few specific time references")
            suggestions.append("Include specific timeframes (e.g., 'Month 6: Complete data collection')")
        
        # Check for milestones and deliverables
        milestone_terms = ['milestone', 'deliverable', 'completion', 'deadline', 'target']
        milestone_count = sum(text.lower().count(term) for term in milestone_terms)
        
        if milestone_count >= 3:
            score += 15
        elif milestone_count == 0:
            issues.append("No clear milestones or deliverables identified")
            suggestions.append("Define specific milestones and deliverables with target dates")
        
        return {
            'score': max(0, min(100, score)),
            'issues': issues,
            'suggestions': suggestions,
            'temporal_detail_level': temporal_matches,
            'milestone_count': milestone_count
        }
    
    def _analyze_team(self, text, funder_theme):
        """
        Analyze team/personnel section
        """
        if not text:
            return {
                'score': 30,
                'issues': ['Team section not clearly identified'],
                'suggestions': ['Add information about key team members and their qualifications']
            }
        
        score = 50
        issues = []
        suggestions = []
        
        # Check for team qualifications
        qualification_terms = [
            'experience', 'expertise', 'qualification', 'background',
            'PhD', 'degree', 'professor', 'researcher', 'published'
        ]
        
        qual_mentions = sum(text.lower().count(term) for term in qualification_terms)
        if qual_mentions >= 5:
            score += 20
        elif qual_mentions >= 2:
            score += 10
        else:
            issues.append("Limited information about team qualifications")
            suggestions.append("Highlight relevant experience and expertise of key team members")
        
        # Check for role clarity
        role_terms = ['PI', 'investigator', 'coordinator', 'analyst', 'manager', 'lead', 'responsible']
        if any(term in text.lower() for term in role_terms):
            score += 15
        else:
            issues.append("Unclear team roles and responsibilities")
            suggestions.append("Clearly define roles and responsibilities for each team member")
        
        return {
            'score': max(0, min(100, score)),
            'issues': issues,
            'suggestions': suggestions,
            'qualification_strength': qual_mentions
        }
    
    def _generate_smart_suggestions(self, sections, funder_theme, overall_score):
        """
        Generate intelligent, prioritized suggestions based on analysis
        """
        suggestions = []
        
        # Priority 1: Critical missing elements
        if overall_score < 40:
            suggestions.append({
                'priority': 'CRITICAL',
                'category': 'Foundation',
                'suggestion': 'Your proposal needs fundamental strengthening. Focus on clearly articulating your methodology, expected impact, and project timeline.',
                'estimated_impact': '+25-35 points'
            })
        
        # Priority 2: Section-specific improvements
        for section_name, section_data in sections.items():
            if section_data and len(section_data) > 50:  # Has substantial content
                section_suggestions = self._get_section_specific_suggestions(section_name, section_data, funder_theme)
                suggestions.extend(section_suggestions)
        
        # Priority 3: Funder alignment
        suggestions.append(self._get_funder_alignment_suggestions(funder_theme, sections))
        
        # Priority 4: Language and presentation
        if overall_score < 70:
            suggestions.append({
                'priority': 'MEDIUM',
                'category': 'Presentation',
                'suggestion': 'Improve readability by using shorter sentences, active voice, and clearer transitions between ideas.',
                'estimated_impact': '+8-12 points'
            })
        
        return sorted(suggestions, key=lambda x: {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}[x['priority']])
    
    def _generate_rewrite_examples(self, sections):
        """
        Generate specific rewrite examples for weak sections
        """
        examples = []
        
        for section_name, section_text in sections.items():
            if section_text and len(section_text) > 100:
                weak_sentences = self._identify_weak_sentences(section_text)
                for weak_sentence in weak_sentences[:2]:  # Max 2 examples per section
                    improved_sentence = self._improve_sentence(weak_sentence, section_name)
                    examples.append({
                        'section': section_name,
                        'original': weak_sentence,
                        'improved': improved_sentence,
                        'improvement_type': self._classify_improvement_type(weak_sentence, improved_sentence)
                    })
        
        return examples[:5]  # Limit to 5 examples total
    
    def _identify_weak_sentences(self, text):
        """
        Identify sentences that could be improved
        """
        sentences = re.split(r'[.!?]+', text)
        weak_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 20:  # Too short
                continue
                
            # Check for passive voice
            if re.search(r'\b(?:was|were|is|are|been|be)\s+\w+(?:ed|en)\b', sentence):
                weak_sentences.append(sentence)
            # Check for vague language
            elif any(vague in sentence.lower() for vague in ['may', 'might', 'could', 'possibly', 'potentially']):
                weak_sentences.append(sentence)
            # Check for overly complex sentences
            elif len(sentence.split()) > 25:
                weak_sentences.append(sentence)
        
        return weak_sentences[:3]  # Return top 3 weak sentences
    
    def _improve_sentence(self, sentence, section_type):
        """
        Generate improved version of a weak sentence
        """
        # This is a simplified example - in practice, you might use more sophisticated NLP
        improved = sentence
        
        # Convert passive to active voice (simplified)
        passive_patterns = [
            (r'(\w+)\s+(?:was|were)\s+(\w+ed)\s+by\s+(\w+)', r'\3 \2 \1'),
            (r'(?:was|were)\s+(\w+ed)', r'we \1')
        ]
        
        for pattern, replacement in passive_patterns:
            improved = re.sub(pattern, replacement, improved, flags=re.IGNORECASE)
        
        # Replace vague language with specific terms
        vague_replacements = {
            'may': 'will',
            'might': 'will',
            'could': 'will',
            'possibly': '',
            'potentially': ''
        }
        
        for vague, specific in vague_replacements.items():
            improved = re.sub(r'\b' + vague + r'\b', specific, improved, flags=re.IGNORECASE)
        
        # Clean up extra spaces
        improved = re.sub(r'\s+', ' ', improved).strip()
        
        return improved
    
    def _classify_improvement_type(self, original, improved):
        """
        Classify the type of improvement made
        """
        if 'was' in original.lower() or 'were' in original.lower():
            return 'Passive to Active Voice'
        elif any(vague in original.lower() for vague in ['may', 'might', 'could']):
            return 'Reduce Uncertainty Language'
        elif len(original.split()) > len(improved.split()):
            return 'Simplify Complex Sentence'
        else:
            return 'General Clarity Improvement'
    
    def _calculate_funding_probability_with_confidence(self, overall_score, funder_theme, 
                                                     past_success, team_size, infra_score):
        """
        Calculate funding probability with confidence intervals
        """
        # Base probability from overall score
        base_prob = overall_score / 100
        
        # Adjust for institutional factors
        institutional_multiplier = (
            (past_success * 0.4) + 
            (min(team_size / 10, 1.0) * 0.3) + 
            (infra_score / 5 * 0.3)
        )
        
        # Funder-specific adjustments
        funder_multipliers = {
            'tetfund': 0.9,  # Slightly more competitive
            'nsf': 0.85,     # Highly competitive
            'nih': 0.8,      # Very competitive
            'european_commission': 0.75,  # Extremely competitive
            'general': 1.0
        }
        
        funder_mult = funder_multipliers.get(funder_theme, 1.0)
        
        # Calculate final probability
        final_prob = base_prob * institutional_multiplier * funder_mult
        final_prob = max(0.05, min(0.95, final_prob))  # Clamp between 5-95%
        
        # Calculate confidence interval
        confidence_range = 0.15 * (1 - abs(final_prob - 0.5) * 2)  # Narrower CI for extreme probabilities
        lower_bound = max(0.01, final_prob - confidence_range)
        upper_bound = min(0.99, final_prob + confidence_range)
        
        return {
            'probability': final_prob,
            'percentage': int(final_prob * 100),
            'confidence_interval': {
                'lower': int(lower_bound * 100),
                'upper': int(upper_bound * 100)
            },
            'funding_tier': self._classify_funding_tier(final_prob)
        }
    
    def _classify_funding_tier(self, probability):
        """
        Classify proposal into funding tiers
        """
        if probability >= 0.75:
            return {'tier': 'Excellent', 'description': 'Strong funding potential'}
        elif probability >= 0.60:
            return {'tier': 'Competitive', 'description': 'Good chances with minor improvements'}
        elif probability >= 0.40:
            return {'tier': 'Developing', 'description': 'Needs significant strengthening'}
        else:
            return {'tier': 'Needs Major Revision', 'description': 'Fundamental improvements required'}
    
    def _benchmark_against_successful_proposals(self, text, funder_theme):
        """
        Benchmark against patterns from successful proposals
        """
        # This would ideally use a database of successful proposals
        # For now, we'll use heuristic benchmarks
        
        benchmarks = {
            'word_density': {
                'methodology_keywords': len(re.findall(r'\b(?:method|approach|technique|procedure)\b', text.lower())),
                'impact_keywords': len(re.findall(r'\b(?:impact|outcome|result|benefit)\b', text.lower())),
                'evidence_keywords': len(re.findall(r'\b(?:data|evidence|proof|validation)\b', text.lower()))
            },
            'structural_elements': {
                'has_clear_objectives': bool(re.search(r'(?:objective|goal|aim)', text.lower())),
                'has_timeline': bool(re.search(r'(?:timeline|schedule|phase)', text.lower())),
                'has_evaluation': bool(re.search(r'(?:evaluat|assess|measure)', text.lower()))
            }
        }
        
        # Compare against successful proposal patterns
        successful_thresholds = {
            'methodology_keywords': 8,
            'impact_keywords': 6,
            'evidence_keywords': 4
        }
        
        comparison = {}
        for metric, threshold in successful_thresholds.items():
            actual_count = benchmarks['word_density'][metric]
            comparison[metric] = {
                'your_proposal': actual_count,
                'successful_average': threshold,
                'performance': 'Above Average' if actual_count >= threshold else 'Below Average'
            }
        
        return {
            'comparison': comparison,
            'overall_benchmark': 'Competitive' if sum(1 for v in comparison.values() if v['performance'] == 'Above Average') >= 2 else 'Needs Improvement'
        }
    
    def _extract_key_phrases(self, text):
        """
        Extract key phrases that indicate strong proposal elements
        """
        # Define high-impact phrase patterns
        strong_phrases = [
            r'\b(?:significant|substantial|major)\s+(?:impact|improvement|advancement)\b',
            r'\b(?:proven|validated|established)\s+(?:method|approach|technique)\b',
            r'\b(?:comprehensive|systematic|rigorous)\s+(?:analysis|evaluation|study)\b',
            r'\b(?:innovative|novel|groundbreaking)\s+(?:solution|approach|method)\b',
            r'\b(?:evidence-based|data-driven)\s+(?:approach|decision|analysis)\b'
        ]
        
        found_phrases = []
        for pattern in strong_phrases:
            matches = re.findall(pattern, text, re.IGNORECASE)
            found_phrases.extend(matches)
        
        return found_phrases[:5]  # Return top 5 key phrases
    
    def _get_section_specific_suggestions(self, section_name, section_text, funder_theme):
        """
        Generate section-specific improvement suggestions
        """
        suggestions = []
        
        if section_name == 'methodology' and len(section_text) < 300:
            suggestions.append({
                'priority': 'HIGH',
                'category': 'Methodology',
                'suggestion': 'Expand methodology section with detailed procedures, validation methods, and risk mitigation strategies.',
                'estimated_impact': '+15-20 points'
            })
        
        if section_name == 'impact' and not re.search(r'\d+%|\d+\s*fold', section_text):
            suggestions.append({
                'priority': 'HIGH',
                'category': 'Impact',
                'suggestion': 'Add quantifiable impact metrics (e.g., "30% improvement", "500 beneficiaries", "2x faster processing").',
                'estimated_impact': '+10-15 points'
            })
        
        if section_name == 'budget' and not re.search(r'[$£€¥₹]\s*[\d,]+', section_text):
            suggestions.append({
                'priority': 'MEDIUM',
                'category': 'Budget',
                'suggestion': 'Include specific cost estimates and justify major budget categories.',
                'estimated_impact': '+8-12 points'
            })
        
        return suggestions
    
    def _get_funder_alignment_suggestions(self, funder_theme, sections):
        """
        Generate funder-specific alignment suggestions
        """
        funder_specific_advice = {
            'tetfund': {
                'focus': 'tertiary education, capacity building, infrastructure development',
                'keywords': ['higher education', 'university', 'academic excellence', 'capacity building', 'Nigerian context'],
                'suggestion': 'Emphasize contribution to Nigerian higher education system and institutional capacity building.'
            },
            'nsf': {
                'focus': 'scientific merit, broader impacts, innovation',
                'keywords': ['scientific merit', 'broader impacts', 'interdisciplinary', 'innovation', 'STEM education'],
                'suggestion': 'Strengthen scientific merit discussion and clearly articulate broader impacts on society and education.'
            },
            'nih': {
                'focus': 'health outcomes, clinical relevance, translational research',
                'keywords': ['clinical translation', 'patient outcomes', 'health impact', 'biomedical significance'],
                'suggestion': 'Emphasize clinical relevance and potential for improving patient health outcomes.'
            },
            'european_commission': {
                'focus': 'European excellence, innovation, societal challenges',
                'keywords': ['European added value', 'innovation', 'societal challenges', 'sustainability'],
                'suggestion': 'Highlight European dimension, innovation potential, and contribution to addressing societal challenges.'
            }
        }
        
        if funder_theme in funder_specific_advice:
            advice = funder_specific_advice[funder_theme]
            
            # Check if funder-specific keywords are present
            all_text = ' '.join(sections.values()).lower()
            missing_keywords = [kw for kw in advice['keywords'] if kw not in all_text]
            
            if missing_keywords:
                return {
                    'priority': 'HIGH',
                    'category': 'Funder Alignment',
                    'suggestion': f"For {funder_theme.upper()}: {advice['suggestion']} Consider incorporating: {', '.join(missing_keywords[:3])}",
                    'estimated_impact': '+20-25 points'
                }
        
        return {
            'priority': 'MEDIUM',
            'category': 'Funder Alignment',
            'suggestion': 'Review funder priorities and ensure your proposal directly addresses their key focus areas.',
            'estimated_impact': '+10-15 points'
        }
    
    def _classify_methodology_type(self, text):
        """
        Classify the type of methodology described
        """
        methodology_types = {
            'quantitative': ['quantitative', 'statistical', 'numerical', 'measurement', 'survey', 'regression'],
            'qualitative': ['qualitative', 'interview', 'ethnographic', 'case study', 'observation', 'narrative'],
            'mixed_methods': ['mixed methods', 'mixed-methods', 'triangulation', 'sequential', 'concurrent'],
            'experimental': ['experimental', 'randomized', 'controlled trial', 'intervention', 'treatment'],
            'computational': ['computational', 'simulation', 'modeling', 'algorithm', 'machine learning']
        }
        
        text_lower = text.lower()
        detected_types = []
        
        for method_type, keywords in methodology_types.items():
            if any(keyword in text_lower for keyword in keywords):
                detected_types.append(method_type)
        
        if not detected_types:
            return 'unspecified'
        elif len(detected_types) > 1:
            return 'multi-approach'
        else:
            return detected_types[0]
    
    def _load_improvement_templates(self):
        """
        Load templates for common improvement suggestions
        """
        return {
            'weak_methodology': [
                "Consider adding detailed step-by-step procedures for your {method_type} approach.",
                "Include validation methods to ensure reliability of your {method_type} results.",
                "Add risk mitigation strategies for potential methodological challenges."
            ],
            'unclear_impact': [
                "Quantify your expected impact with specific metrics (e.g., '30% improvement in {outcome}').",
                "Distinguish between short-term and long-term impacts of your project.",
                "Connect your project outcomes to broader societal or scientific benefits."
            ],
            'poor_structure': [
                "Organize content with clear headings and logical flow between sections.",
                "Add transition sentences to connect different parts of your argument.",
                "Include a summary statement at the end of major sections."
            ]
        }

    def generate_executive_summary(self, analysis_result):
        """
        Generate an executive summary of the analysis
        """
        overall_score = analysis_result.get('overall_score', 0)
        funding_prob = analysis_result.get('funding_probability', {})
        
        # Determine overall assessment
        if overall_score >= 80:
            assessment = "EXCELLENT - Ready for submission with minor polish"
            color_code = "🟢"
        elif overall_score >= 65:
            assessment = "STRONG - Competitive with targeted improvements"
            color_code = "🟡"
        elif overall_score >= 45:
            assessment = "DEVELOPING - Needs significant strengthening"
            color_code = "🟠"
        else:
            assessment = "NEEDS MAJOR REVISION - Fundamental improvements required"
            color_code = "🔴"
        
        summary = f"""
# {color_code} EXECUTIVE SUMMARY

**Overall Assessment:** {assessment}
**Composite Score:** {overall_score:.1f}/100
**Funding Probability:** {funding_prob.get('percentage', 0)}% ({funding_prob.get('confidence_interval', {}).get('lower', 0)}-{funding_prob.get('confidence_interval', {}).get('upper', 0)}% confidence interval)
**Funding Tier:** {funding_prob.get('funding_tier', {}).get('tier', 'Unknown')}

## 📊 SECTION BREAKDOWN
"""
        
        # Add section scores
        section_analysis = analysis_result.get('section_analysis', {})
        for section, data in section_analysis.items():
            score = data.get('score', 0)
            status = "✅" if score >= 70 else "⚠️" if score >= 50 else "❌"
            summary += f"- **{section.title()}:** {score:.0f}% {status}\n"
        
        # Add top priorities
        suggestions = analysis_result.get('improvement_suggestions', [])
        critical_suggestions = [s for s in suggestions if s.get('priority') == 'CRITICAL']
        
        if critical_suggestions:
            summary += f"\n## 🚨 CRITICAL PRIORITIES\n"
            for suggestion in critical_suggestions[:3]:
                summary += f"- {suggestion['suggestion']} *({suggestion.get('estimated_impact', 'N/A')})*\n"
        
        return summary

# Usage example and integration
def integrate_with_existing_system():
    """
    Example of how to integrate the enhanced analyzer with existing system
    """
    analyzer = EnhancedGrantAnalyzer()
    
    # Mock proposal text for demonstration
    sample_proposal = """
    Abstract: We propose to develop an AI-powered educational platform for improving 
    mathematics learning outcomes in Nigerian universities. Our approach combines 
    adaptive learning algorithms with personalized feedback mechanisms.
    
    Methodology: The project will employ a mixed-methods research design, combining 
    quantitative analysis of student performance data with qualitative interviews. 
    We will develop the platform using agile development principles and validate 
    its effectiveness through controlled trials with 500 students across 3 universities.
    
    Expected Impact: We anticipate 30% improvement in mathematics test scores and 
    40% increase in student engagement. The platform will benefit approximately 
    10,000 students annually once fully implemented.
    
    Budget: Total project cost is estimated at ₦15,000,000 over 24 months, 
    including personnel (₦8,000,000), equipment (₦4,000,000), and operational 
    costs (₦3,000,000).
    
    Timeline: Phase 1 (Months 1-6): Platform development and initial testing
    Phase 2 (Months 7-12): Pilot implementation and data collection
    Phase 3 (Months 13-18): Full deployment and evaluation
    Phase 4 (Months 19-24): Analysis, reporting, and sustainability planning
    """
    
    # Analyze the proposal
    result = analyzer.analyze_proposal_comprehensive(
        sample_proposal, 
        funder_theme="tetfund",
        past_success=0.75,
        team_size=8,
        infra_score=4
    )
    
    # Generate executive summary
    executive_summary = analyzer.generate_executive_summary(result)
    
    return result, executive_summary

if __name__ == "__main__":
    # Test the enhanced analyzer
    result, summary = integrate_with_existing_system()
    
    print("=== ENHANCED GRANT ANALYSIS RESULTS ===")
    print(summary)
    print("\n=== DETAILED IMPROVEMENT SUGGESTIONS ===")
    for suggestion in result['improvement_suggestions']:
        print(f"[{suggestion['priority']}] {suggestion['category']}: {suggestion['suggestion']}")
    
    print("\n=== REWRITE EXAMPLES ===")
    for example in result['rewrite_examples']:
        print(f"\n{example['section'].upper()} - {example['improvement_type']}:")
        print(f"Original: {example['original']}")
        print(f"Improved: {example['improved']}")