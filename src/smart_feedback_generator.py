# src/smart_feedback_generator.py
import re
import json
from datetime import datetime
from typing import Dict, List, Tuple, Optional

class SmartFeedbackGenerator:
    """
    Intelligent feedback generator that provides personalized, actionable coaching
    for grant proposal improvement
    """
    
    def __init__(self):
        self.coaching_database = self._initialize_coaching_database()
        self.improvement_patterns = self._load_improvement_patterns()
        self.success_benchmarks = self._load_success_benchmarks()
    
    def generate_personalized_feedback(self, text: str, funder_theme: str, 
                                     current_score: float, target_score: float = 80.0,
                                     user_expertise: str = "intermediate") -> Dict:
        """
        Generate personalized feedback with specific improvement roadmap
        
        Args:
            text: Proposal text
            funder_theme: Target funder
            current_score: Current proposal score
            target_score: Desired score
            user_expertise: User's grant writing experience level
            
        Returns:
            Comprehensive feedback with personalized coaching
        """
        
        feedback = {
            'executive_summary': self._create_executive_summary(current_score, target_score, funder_theme),
            'improvement_roadmap': self._generate_improvement_roadmap(text, current_score, target_score, funder_theme),
            'specific_rewrites': self._generate_smart_rewrites(text, funder_theme),
            'competitive_positioning': self._analyze_competitive_position(text, funder_theme, current_score),
            'personalized_coaching': self._generate_personalized_coaching(user_expertise, current_score, funder_theme),
            'success_probability_analysis': self._detailed_probability_analysis(current_score, funder_theme),
            'action_plan': self._create_action_plan(text, current_score, target_score),
            'benchmarking': self._benchmark_against_funded_proposals(text, funder_theme)
        }
        
        return feedback
    
    def _create_executive_summary(self, current_score: float, target_score: float, funder_theme: str) -> Dict:
        """Create executive summary with key insights"""
        
        score_gap = target_score - current_score
        improvement_category = self._classify_improvement_need(score_gap)
        
        if current_score >= 80:
            status = "🌟 EXCELLENCE TIER"
            message = "Your proposal demonstrates exceptional quality and is ready for submission."
            timeline = "1-2 weeks for final polish"
            
        elif current_score >= 65:
            status = "🎯 COMPETITIVE TIER"
            message = "Strong foundation with strategic improvements needed for top-tier competitiveness."
            timeline = "3-4 weeks for targeted enhancements"
            
        elif current_score >= 45:
            status = "🔧 DEVELOPMENT TIER"
            message = "Good potential requiring systematic strengthening of core elements."
            timeline = "6-8 weeks for comprehensive revision"
            
        else:
            status = "🚧 FOUNDATION TIER"
            message = "Significant restructuring needed to meet competitive standards."
            timeline = "10-12 weeks for major revision"
        
        return {
            'status': status,
            'message': message,
            'current_score': current_score,
            'target_score': target_score,
            'score_gap': score_gap,
            'improvement_category': improvement_category,
            'estimated_timeline': timeline,
            'funder_competitiveness': self._assess_funder_competitiveness(current_score, funder_theme)
        }
    
    def _generate_improvement_roadmap(self, text: str, current_score: float, 
                                    target_score: float, funder_theme: str) -> List[Dict]:
        """Generate step-by-step improvement roadmap"""
        
        roadmap = []
        score_gap = target_score - current_score
        
        # Phase 1: Foundation (0-30 points needed)
        if score_gap > 0:
            foundation_tasks = []
            
            # Check methodology strength
            if self._assess_methodology_strength(text) < 0.6:
                foundation_tasks.append({
                    'task': 'Strengthen methodology section',
                    'description': 'Add detailed procedures, validation methods, and risk mitigation',
                    'impact': '+15-20 points',
                    'time_estimate': '1-2 weeks',
                    'difficulty': 'Medium'
                })
            
            # Check impact clarity
            if not re.search(r'\d+%|\d+\s*(?:fold|times|participants|beneficiaries)', text):
                foundation_tasks.append({
                    'task': 'Quantify expected impact',
                    'description': 'Add specific, measurable outcomes with target numbers',
                    'impact': '+12-18 points',
                    'time_estimate': '3-5 days',
                    'difficulty': 'Easy'
                })
            
            # Funder alignment
            alignment_score = self._calculate_funder_alignment(text, funder_theme)
            if alignment_score < 0.7:
                foundation_tasks.append({
                    'task': f'Enhance {funder_theme.upper()} alignment',
                    'description': f'Incorporate key {funder_theme} priorities and terminology',
                    'impact': '+10-15 points',
                    'time_estimate': '1 week',
                    'difficulty': 'Medium'
                })
            
            if foundation_tasks:
                roadmap.append({
                    'phase': 'Phase 1: Foundation Building',
                    'duration': '2-3 weeks',
                    'total_potential_impact': '+37-53 points',
                    'tasks': foundation_tasks
                })
        
        # Phase 2: Enhancement (refining for top-tier)
        if score_gap > 20:
            enhancement_tasks = [
                {
                    'task': 'Improve writing clarity and flow',
                    'description': 'Enhance readability, eliminate passive voice, strengthen transitions',
                    'impact': '+8-12 points',
                    'time_estimate': '1-2 weeks',
                    'difficulty': 'Medium'
                },
                {
                    'task': 'Add compelling evidence base',
                    'description': 'Include pilot data, preliminary results, or strong literature support',
                    'impact': '+10-15 points',
                    'time_estimate': '1 week',
                    'difficulty': 'Hard'
                }
            ]
            
            roadmap.append({
                'phase': 'Phase 2: Enhancement',
                'duration': '2-3 weeks',
                'total_potential_impact': '+18-27 points',
                'tasks': enhancement_tasks
            })
        
        # Phase 3: Excellence (final optimization)
        excellence_tasks = [
            {
                'task': 'Professional polish and review',
                'description': 'Final editing, formatting, and expert review',
                'impact': '+5-8 points',
                'time_estimate': '3-5 days',
                'difficulty': 'Easy'
            }
        ]
        
        roadmap.append({
            'phase': 'Phase 3: Excellence Polish',
            'duration': '1 week',
            'total_potential_impact': '+5-8 points',
            'tasks': excellence_tasks
        })
        
        return roadmap
    
    def _generate_smart_rewrites(self, text: str, funder_theme: str) -> List[Dict]:
        """Generate intelligent rewrite examples with explanations"""
        
        rewrites = []
        
        # Find weak sentences
        sentences = re.split(r'[.!?]+', text)
        
        for sentence in sentences[:5]:  # Analyze first 5 sentences
            sentence = sentence.strip()
            if len(sentence) < 20:
                continue
                
            issues = self._diagnose_sentence_issues(sentence)
            if issues:
                improved_sentence = self._improve_sentence_intelligently(sentence, issues, funder_theme)
                
                rewrites.append({
                    'original': sentence,
                    'improved': improved_sentence,
                    'issues_fixed': issues,
                    'improvement_techniques': self._explain_improvement_techniques(sentence, improved_sentence),
                    'impact_explanation': self._explain_improvement_impact(issues)
                })
        
        return rewrites[:3]  # Return top 3 examples
    
    def _diagnose_sentence_issues(self, sentence: str) -> List[str]:
        """Diagnose specific issues in a sentence"""
        issues = []
        
        # Check for passive voice
        if re.search(r'\b(?:was|were|is|are|been|be)\s+\w+(?:ed|en)\b', sentence):
            issues.append('passive_voice')
        
        # Check for vague language
        vague_words = ['may', 'might', 'could', 'possibly', 'potentially', 'seems', 'appears']
        if any(word in sentence.lower() for word in vague_words):
            issues.append('vague_language')
        
        # Check for wordiness
        if len(sentence.split()) > 25:
            issues.append('too_wordy')
        
        # Check for weak verbs
        weak_verbs = ['utilize', 'implement', 'facilitate', 'enhance', 'improve']
        if any(verb in sentence.lower() for verb in weak_verbs):
            issues.append('weak_verbs')
        
        # Check for nominalizations
        if re.search(r'\b\w+tion\b|\b\w+ment\b|\b\w+ness\b', sentence):
            issues.append('nominalization')
        
        return issues
    
    def _improve_sentence_intelligently(self, sentence: str, issues: List[str], funder_theme: str) -> str:
        """Intelligently improve sentence based on diagnosed issues"""
        improved = sentence
        
        # Fix passive voice
        if 'passive_voice' in issues:
            # Convert "X was done by Y" to "Y did X"
            improved = re.sub(r'(\w+)\s+(?:was|were)\s+(\w+(?:ed|en))\s+by\s+(\w+)', 
                            r'\3 \2 \1', improved, flags=re.IGNORECASE)
            # Convert "X was done" to "We did X" 
            improved = re.sub(r'(?:was|were)\s+(\w+(?:ed|en))', r'we \1', improved, flags=re.IGNORECASE)
        
        # Fix vague language
        if 'vague_language' in issues:
            vague_replacements = {
                'may': 'will', 'might': 'will', 'could': 'will',
                'possibly': '', 'potentially': '', 'seems to': 'is',
                'appears to': 'is'
            }
            for vague, strong in vague_replacements.items():
                improved = re.sub(r'\b' + vague + r'\b', strong, improved, flags=re.IGNORECASE)
        
        # Fix weak verbs
        if 'weak_verbs' in issues:
            verb_replacements = {
                'utilize': 'use', 'implement': 'apply', 'facilitate': 'enable',
                'enhance': 'strengthen', 'improve': 'boost'
            }
            for weak, strong in verb_replacements.items():
                improved = re.sub(r'\b' + weak + r'\b', strong, improved, flags=re.IGNORECASE)
        
        # Simplify wordiness by removing redundant phrases
        if 'too_wordy' in issues:
            wordy_phrases = {
                'in order to': 'to', 'due to the fact that': 'because',
                'at this point in time': 'now', 'despite the fact that': 'although'
            }
            for wordy, concise in wordy_phrases.items():
                improved = re.sub(r'\b' + wordy + r'\b', concise, improved, flags=re.IGNORECASE)
        
        # Clean up extra spaces and punctuation
        improved = re.sub(r'\s+', ' ', improved).strip()
        improved = improved.replace(' ,', ',').replace(' .', '.')
        
        return improved
    
    def _explain_improvement_techniques(self, original: str, improved: str) -> List[str]:
        """Explain what techniques were used to improve the sentence"""
        techniques = []
        
        if 'was' in original.lower() and 'was' not in improved.lower():
            techniques.append('Converted passive voice to active voice for stronger impact')
        
        if len(original.split()) > len(improved.split()):
            techniques.append('Eliminated redundant words for conciseness')
        
        if any(word in original.lower() for word in ['may', 'might', 'could']) and \
           not any(word in improved.lower() for word in ['may', 'might', 'could']):
            techniques.append('Replaced uncertain language with confident statements')
        
        if 'utilize' in original.lower() and 'use' in improved.lower():
            techniques.append('Replaced complex words with simpler, clearer alternatives')
        
        return techniques
    
    def _explain_improvement_impact(self, issues: List[str]) -> str:
        """Explain why the improvement matters"""
        impact_explanations = {
            'passive_voice': 'Active voice makes your research approach sound more confident and direct',
            'vague_language': 'Definitive statements increase reviewer confidence in your ability to deliver',
            'too_wordy': 'Concise writing respects reviewers\' time and improves clarity',
            'weak_verbs': 'Strong verbs create more compelling and memorable proposals',
            'nominalization': 'Using verbs instead of noun forms makes writing more dynamic'
        }
        
        explanations = [impact_explanations.get(issue, '') for issue in issues]
        return '; '.join(filter(None, explanations))
    
    def _analyze_competitive_position(self, text: str, funder_theme: str, current_score: float) -> Dict:
        """Analyze competitive positioning against typical funded proposals"""
        
        # Simulate competitive analysis based on funder
        competition_levels = {
            'nih': {'success_rate': 0.20, 'minimum_competitive_score': 75},
            'nsf': {'success_rate': 0.25, 'minimum_competitive_score': 73},
            'tetfund': {'success_rate': 0.35, 'minimum_competitive_score': 65},
            'european_commission': {'success_rate': 0.15, 'minimum_competitive_score': 78},
            'general': {'success_rate': 0.30, 'minimum_competitive_score': 70}
        }
        
        comp_data = competition_levels.get(funder_theme, competition_levels['general'])
        min_score = comp_data['minimum_competitive_score']
        success_rate = comp_data['success_rate']
        
        if current_score >= min_score + 10:
            tier = "Top Tier (90th percentile)"
            positioning = "Excellent competitive position"
        elif current_score >= min_score:
            tier = "Competitive Tier (70th percentile)"
            positioning = "Good competitive position"
        elif current_score >= min_score - 10:
            tier = "Developing Tier (50th percentile)"
            positioning = "Needs strengthening for competitiveness"
        else:
            tier = "Foundation Tier (30th percentile)"
            positioning = "Requires major improvements"
        
        return {
            'current_tier': tier,
            'positioning': positioning,
            'funder_success_rate': f"{success_rate*100:.0f}%",
            'minimum_competitive_score': min_score,
            'score_gap_to_competitive': max(0, min_score - current_score),
            'percentile_estimate': self._estimate_percentile(current_score, min_score),
            'funding_odds': self._calculate_funding_odds(current_score, comp_data)
        }
    
    def _generate_personalized_coaching(self, expertise_level: str, current_score: float, 
                                      funder_theme: str) -> Dict:
        """Generate personalized coaching based on user experience level"""
        
        coaching = {
            'beginner': {
                'focus': 'Foundation building and basic structure',
                'priority_skills': ['Clear objective statements', 'Basic methodology', 'Simple impact metrics'],
                'recommended_resources': [
                    'Grant Writing 101: Structure and Basics',
                    'Understanding Reviewer Perspectives',
                    'Common Grant Writing Mistakes to Avoid'
                ],
                'time_investment': '2-3 hours daily for 8-10 weeks'
            },
            'intermediate': {
                'focus': 'Competitive differentiation and strategic positioning',
                'priority_skills': ['Compelling narrative', 'Evidence integration', 'Funder alignment'],
                'recommended_resources': [
                    'Advanced Grant Strategy',
                    'Successful Proposal Examples Database',
                    'Reviewer Training Materials'
                ],
                'time_investment': '1-2 hours daily for 4-6 weeks'
            },
            'advanced': {
                'focus': 'Excellence optimization and fine-tuning',
                'priority_skills': ['Cutting-edge positioning', 'Risk mitigation', 'Innovation articulation'],
                'recommended_resources': [
                    'Elite Proposal Analysis',
                    'Funding Panel Insights',
                    'Strategic Communication Masterclass'
                ],
                'time_investment': '30-60 minutes daily for 2-3 weeks'
            }
        }
        
        user_coaching = coaching.get(expertise_level, coaching['intermediate'])
        
        # Customize based on current score
        if current_score < 40:
            user_coaching['immediate_focus'] = 'Fix fundamental structural issues before advanced techniques'
        elif current_score < 70:
            user_coaching['immediate_focus'] = 'Strengthen core content and improve clarity'
        else:
            user_coaching['immediate_focus'] = 'Polish and optimize for competitive edge'
        
        return user_coaching
    
    def _detailed_probability_analysis(self, current_score: float, funder_theme: str) -> Dict:
        """Provide detailed probability analysis with scenarios"""
        
        base_probability = current_score / 100
        
        # Scenario analysis
        scenarios = {
            'current_state': {
                'probability': base_probability,
                'description': 'If submitted today without changes'
            },
            'minor_improvements': {
                'probability': min(0.95, base_probability * 1.2),
                'description': 'With 2-3 weeks of focused improvements (+10-15 points)'
            },
            'major_revision': {
                'probability': min(0.95, base_probability * 1.5),
                'description': 'With comprehensive 6-8 week revision (+20-30 points)'
            }
        }
        
        # Convert to percentages
        for scenario in scenarios.values():
            scenario['percentage'] = int(scenario['probability'] * 100)
        
        return {
            'scenarios': scenarios,
            'recommended_scenario': 'major_revision' if current_score < 65 else 'minor_improvements',
            'confidence_factors': self._identify_confidence_factors(current_score, funder_theme),
            'risk_factors': self._identify_risk_factors(current_score, funder_theme)
        }
    
    def _create_action_plan(self, text: str, current_score: float, target_score: float) -> Dict:
        """Create specific, time-bound action plan"""
        
        score_gap = target_score - current_score
        weeks_needed = max(2, int(score_gap / 8))  # Roughly 8 points per week of focused work
        
        # Week-by-week breakdown
        weekly_plan = []
        
        if score_gap > 20:
            # Week 1-2: Foundation
            weekly_plan.extend([
                {
                    'week': 1,
                    'focus': 'Methodology Strengthening',
                    'specific_tasks': [
                        'Rewrite methodology section with detailed procedures',
                        'Add validation methods and quality controls',
                        'Include risk mitigation strategies'
                    ],
                    'deliverable': 'Complete methodology draft',
                    'success_metric': '+10-15 points expected'
                },
                {
                    'week': 2,
                    'focus': 'Impact Quantification',
                    'specific_tasks': [
                        'Add specific, measurable outcomes',
                        'Include target numbers and beneficiaries',
                        'Connect to broader societal benefits'
                    ],
                    'deliverable': 'Quantified impact section',
                    'success_metric': '+8-12 points expected'
                }
            ])
        
        if score_gap > 10:
            # Week 3-4: Enhancement
            weekly_plan.extend([
                {
                    'week': len(weekly_plan) + 1,
                    'focus': 'Writing Quality Enhancement',
                    'specific_tasks': [
                        'Eliminate passive voice throughout',
                        'Improve sentence structure and flow',
                        'Strengthen transitions between sections'
                    ],
                    'deliverable': 'Polished, readable draft',
                    'success_metric': '+6-10 points expected'
                },
                {
                    'week': len(weekly_plan) + 2,
                    'focus': 'Funder Alignment Optimization',
                    'specific_tasks': [
                        'Integrate funder-specific terminology',
                        'Align objectives with funder priorities',
                        'Emphasize relevant impact dimensions'
                    ],
                    'deliverable': 'Funder-aligned proposal',
                    'success_metric': '+8-12 points expected'
                }
            ])
        
        # Final week: Polish
        weekly_plan.append({
            'week': len(weekly_plan) + 1,
            'focus': 'Final Polish and Review',
            'specific_tasks': [
                'Professional editing and proofreading',
                'Format according to funder guidelines',
                'Expert review and feedback incorporation'
            ],
            'deliverable': 'Submission-ready proposal',
            'success_metric': '+3-5 points expected'
        })
        
        return {
            'total_duration': f"{len(weekly_plan)} weeks",
            'expected_final_score': min(95, current_score + (len(weekly_plan) * 8)),
            'weekly_breakdown': weekly_plan,
            'critical_checkpoints': self._identify_critical_checkpoints(weekly_plan),
            'resource_requirements': self._estimate_resource_requirements(weekly_plan)
        }
    
    def _benchmark_against_funded_proposals(self, text: str, funder_theme: str) -> Dict:
        """Benchmark against characteristics of funded proposals"""
        
        # Simulated benchmarks based on successful proposals
        funded_benchmarks = {
            'tetfund': {
                'avg_word_count': 2800,
                'methodology_density': 3.2,
                'impact_quantification': 0.85,
                'nigerian_context_score': 0.90,
                'capacity_building_emphasis': 0.80
            },
            'nsf': {
                'avg_word_count': 3200,
                'methodology_density': 4.1,
                'broader_impacts_score': 0.95,
                'innovation_indicators': 0.88,
                'collaboration_mentions': 0.75
            },
            'nih': {
                'avg_word_count': 3500,
                'clinical_relevance': 0.90,
                'preliminary_data_strength': 0.85,
                'patient_impact_clarity': 0.92,
                'translational_potential': 0.87
            }
        }
        
        current_benchmarks = funded_benchmarks.get(funder_theme, {})
        if not current_benchmarks:
            return {'message': 'Benchmarking data not available for this funder'}
        
        # Calculate your proposal's metrics
        word_count = len(text.split())
        methodology_density = self._calculate_methodology_density(text)
        
        comparison = {
            'word_count': {
                'your_proposal': word_count,
                'funded_average': current_benchmarks.get('avg_word_count', 3000),
                'status': 'Above' if word_count > current_benchmarks.get('avg_word_count', 3000) * 0.9 else 'Below'
            },
            'methodology_strength': {
                'your_proposal': methodology_density,
                'funded_average': current_benchmarks.get('methodology_density', 3.0),
                'status': 'Above' if methodology_density > current_benchmarks.get('methodology_density', 3.0) * 0.8 else 'Below'
            }
        }
        
        # Overall benchmark performance
        above_benchmark_count = sum(1 for metric in comparison.values() if metric['status'] == 'Above')
        benchmark_performance = above_benchmark_count / len(comparison)
        
        return {
            'comparison': comparison,
            'overall_performance': benchmark_performance,
            'performance_tier': 'Excellent' if benchmark_performance > 0.8 else 'Good' if benchmark_performance > 0.6 else 'Needs Improvement',
            'key_gaps': self._identify_benchmark_gaps(comparison)
        }
    
    def _initialize_coaching_database(self) -> Dict:
        """Initialize database of coaching strategies"""
        return {
            'common_weaknesses': {
                'vague_objectives': {
                    'diagnostic': 'Objectives lack specificity and measurability',
                    'fix': 'Use SMART criteria: Specific, Measurable, Achievable, Relevant, Time-bound',
                    'example': 'Instead of "improve education," write "increase student pass rates by 25% within 18 months"'
                },
                'weak_methodology': {
                    'diagnostic': 'Methodology section lacks detail and rigor',
                    'fix': 'Include step-by-step procedures, validation methods, and quality controls',
                    'example': 'Add: "We will validate results through triangulation of survey data, interviews, and performance metrics"'
                },
                'unclear_impact': {
                    'diagnostic': 'Impact statements are general and unquantified',
                    'fix': 'Specify exact outcomes, beneficiaries, and timelines',
                    'example': 'Transform "will help students" to "will improve learning outcomes for 500+ students across 3 universities"'
                }
            },
            'strength_amplifiers': {
                'innovation': 'Emphasize novel aspects and breakthrough potential',
                'collaboration': 'Highlight partnerships and interdisciplinary approaches',
                'sustainability': 'Demonstrate long-term viability and continued impact',
                'scalability': 'Show potential for broader application and replication'
            }
        }
    
    def _load_improvement_patterns(self) -> Dict:
        """Load patterns for systematic improvements"""
        return {
            'sentence_patterns': {
                'passive_to_active': [
                    (r'(\w+)\s+(?:was|were)\s+(\w+ed)\s+by\s+([^.]+)', r'\3 \2 \1'),
                    (r'(?:was|were|is|are)\s+(\w+ed)', r'we \1')
                ],
                'vague_to_specific': [
                    (r'\bmay\b', 'will'),
                    (r'\bmight\b', 'will'),
                    (r'\bcould potentially\b', 'will'),
                    (r'\bseems to\b', 'is'),
                    (r'\bappears to\b', 'is')
                ],
                'wordy_to_concise': [
                    (r'\bin order to\b', 'to'),
                    (r'\bdue to the fact that\b', 'because'),
                    (r'\bat this point in time\b', 'now'),
                    (r'\bfor the purpose of\b', 'to')
                ]
            }
        }
    
    def _load_success_benchmarks(self) -> Dict:
        """Load benchmarks from successful proposals"""
        return {
            'structure_benchmarks': {
                'abstract_word_count': (150, 250),
                'methodology_percentage': (25, 35),
                'impact_percentage': (20, 30),
                'timeline_detail_score': (0.7, 1.0)
            },
            'content_benchmarks': {
                'quantified_outcomes': 0.8,  # 80% should have quantified outcomes
                'methodology_detail': 0.9,   # 90% should have detailed methodology
                'risk_mitigation': 0.6,      # 60% should address risks
                'innovation_indicators': 0.7  # 70% should show innovation
            }
        }
    
    # Helper methods for various calculations
    
    def _assess_methodology_strength(self, text: str) -> float:
        """Assess strength of methodology section"""
        methodology_keywords = [
            'procedure', 'protocol', 'systematic', 'rigorous', 'validate',
            'control', 'baseline', 'measure', 'analyze', 'evaluate'
        ]
        
        keyword_density = sum(text.lower().count(kw) for kw in methodology_keywords)
        word_count = len(text.split())
        
        return min(1.0, (keyword_density / max(word_count / 100, 1)) * 10)
    
    def _calculate_funder_alignment(self, text: str, funder_theme: str) -> float:
        """Calculate alignment with funder priorities"""
        funder_keywords = {
            'tetfund': ['education', 'university', 'capacity', 'nigeria', 'academic'],
            'nsf': ['research', 'scientific', 'innovation', 'discovery', 'STEM'],
            'nih': ['health', 'medical', 'clinical', 'patient', 'biomedical'],
            'european_commission': ['european', 'innovation', 'excellence', 'impact', 'collaboration']
        }
        
        keywords = funder_keywords.get(funder_theme, [])
        if not keywords:
            return 0.5
        
        alignment_score = sum(text.lower().count(kw) for kw in keywords)
        word_count = len(text.split())
        
        return min(1.0, (alignment_score / max(word_count / 200, 1)))
    
    def _classify_improvement_need(self, score_gap: float) -> str:
        """Classify the type of improvement needed"""
        if score_gap <= 10:
            return 'polish_and_optimize'
        elif score_gap <= 25:
            return 'strengthen_and_enhance'
        else:
            return 'rebuild_foundation'
    
    def _assess_funder_competitiveness(self, score: float, funder_theme: str) -> str:
        """Assess competitiveness for specific funder"""
        thresholds = {
            'nih': 75, 'nsf': 73, 'european_commission': 78,
            'tetfund': 65, 'general': 70
        }
        
        threshold = thresholds.get(funder_theme, 70)
        
        if score >= threshold + 10:
            return 'Highly Competitive'
        elif score >= threshold:
            return 'Competitive'
        elif score >= threshold - 10:
            return 'Moderately Competitive'
        else:
            return 'Needs Strengthening'
    
    def _estimate_percentile(self, score: float, min_competitive: float) -> int:
        """Estimate percentile ranking"""
        if score >= min_competitive + 15:
            return 90
        elif score >= min_competitive + 10:
            return 80
        elif score >= min_competitive + 5:
            return 70
        elif score >= min_competitive:
            return 60
        elif score >= min_competitive - 5:
            return 50
        elif score >= min_competitive - 10:
            return 40
        else:
            return 30
    
    def _calculate_funding_odds(self, score: float, comp_data: Dict) -> str:
        """Calculate realistic funding odds"""
        base_success_rate = comp_data['success_rate']
        min_score = comp_data['minimum_competitive_score']
        
        if score >= min_score + 10:
            multiplier = 2.0
        elif score >= min_score:
            multiplier = 1.2
        elif score >= min_score - 5:
            multiplier = 0.8
        else:
            multiplier = 0.3
        
        adjusted_rate = min(0.95, base_success_rate * multiplier)
        return f"{adjusted_rate*100:.0f}%"
    
    def _identify_confidence_factors(self, score: float, funder_theme: str) -> List[str]:
        """Identify factors that increase funding confidence"""
        factors = []
        
        if score >= 70:
            factors.append('Strong overall foundation')
        if score >= 75:
            factors.append('Competitive positioning')
        if score >= 80:
            factors.append('Excellence indicators present')
        
        return factors
    
    def _identify_risk_factors(self, score: float, funder_theme: str) -> List[str]:
        """Identify risk factors that might hurt funding chances"""
        risks = []
        
        if score < 50:
            risks.append('Below competitive threshold')
        if score < 40:
            risks.append('Fundamental structural issues')
        
        return risks
    
    def _calculate_methodology_density(self, text: str) -> float:
        """Calculate methodology keyword density"""
        methodology_terms = [
            'method', 'approach', 'procedure', 'technique', 'protocol',
            'analysis', 'measurement', 'evaluation', 'validation'
        ]
        
        term_count = sum(text.lower().count(term) for term in methodology_terms)
        word_count = len(text.split())
        
        return (term_count / max(word_count / 100, 1))
    
    def _identify_critical_checkpoints(self, weekly_plan: List[Dict]) -> List[str]:
        """Identify critical checkpoints in the improvement plan"""
        checkpoints = []
        
        for week_data in weekly_plan:
            if 'Methodology' in week_data['focus']:
                checkpoints.append(f"Week {week_data['week']}: Methodology completion critical for foundation")
            elif 'Impact' in week_data['focus']:
                checkpoints.append(f"Week {week_data['week']}: Impact quantification essential for competitiveness")
            elif 'Final' in week_data['focus']:
                checkpoints.append(f"Week {week_data['week']}: Final review - last chance for major changes")
        
        return checkpoints
    
    def _estimate_resource_requirements(self, weekly_plan: List[Dict]) -> Dict:
        """Estimate resource requirements for improvement plan"""
        return {
            'time_per_week': '8-12 hours focused writing/revision',
            'expertise_needed': ['Subject matter expert review', 'Professional editing', 'Grant writing guidance'],
            'tools_recommended': ['Grammar checker', 'Reference manager', 'Collaboration platform'],
            'estimated_cost': '$500-1500 for professional services (optional but recommended)'
        }
    
    def _identify_benchmark_gaps(self, comparison: Dict) -> List[str]:
        """Identify key gaps compared to benchmarks"""
        gaps = []
        
        for metric, data in comparison.items():
            if data['status'] == 'Below':
                gaps.append(f"{metric.replace('_', ' ').title()}: {data['your_proposal']} vs {data['funded_average']} average")
        
        return gaps

# Integration example with existing system
def enhance_existing_gradio_app():
    """
    Example of how to integrate SmartFeedbackGenerator with existing Gradio app
    """
    
    feedback_generator = SmartFeedbackGenerator()
    
    def enhanced_analysis_function(file, funder_theme, past_success, team_size, infra_score, 
                                 target_score=80, user_expertise="intermediate"):
        """Enhanced analysis function for Gradio interface"""
        
        # Extract text (using existing function)
        text = extract_text(file.name) if file else ""
        
        # Get basic analysis (using existing enhanced_funding_predictor)
        from enhanced_funding_predictor import EnhancedFundingPredictor
        predictor = EnhancedFundingPredictor()
        current_score, ml_reasons = predictor.predict_funding_probability(
            text, funder_theme, past_success, team_size, infra_score
        )
        
        # Generate smart feedback
        smart_feedback = feedback_generator.generate_personalized_feedback(
            text=text,
            funder_theme=funder_theme,
            current_score=current_score,
            target_score=target_score,
            user_expertise=user_expertise
        )
        
        # Format comprehensive report
        comprehensive_report = format_comprehensive_report(smart_feedback, current_score)
        
        return comprehensive_report, smart_feedback

def format_comprehensive_report(smart_feedback: Dict, current_score: float) -> str:
    """Format the smart feedback into a comprehensive report"""
    
    exec_summary = smart_feedback['executive_summary']
    roadmap = smart_feedback['improvement_roadmap']
    rewrites = smart_feedback['specific_rewrites']
    coaching = smart_feedback['personalized_coaching']
    
    report = f"""
# 🎯 SMART GRANT COACHING REPORT

{exec_summary['status']}
**Current Score:** {current_score:.1f}/100
**Target Score:** {exec_summary['target_score']}/100
**Estimated Timeline:** {exec_summary['estimated_timeline']}

## 📋 IMPROVEMENT ROADMAP

{exec_summary['message']}

"""
    
    for phase in roadmap:
        report += f"\n### {phase['phase']} ({phase['duration']})\n"
        report += f"**Potential Impact:** {phase['total_potential_impact']}\n\n"
        
        for task in phase['tasks']:
            report += f"**{task['task']}**\n"
            report += f"- {task['description']}\n"
            report += f"- Expected Impact: {task['impact']}\n"
            report += f"- Time: {task['time_estimate']} | Difficulty: {task['difficulty']}\n\n"
    
    # Add rewrite examples
    if rewrites:
        report += "\n## ✏️ SMART REWRITE EXAMPLES\n\n"
        for i, rewrite in enumerate(rewrites, 1):
            report += f"### Example {i}: {', '.join(rewrite['issues_fixed']).replace('_', ' ').title()}\n\n"
            report += f"**Original:** {rewrite['original']}\n\n"
            report += f"**Improved:** {rewrite['improved']}\n\n"
            report += f"**Why this works:** {rewrite['impact_explanation']}\n\n"
            report += "**Techniques used:**\n"
            for technique in rewrite['improvement_techniques']:
                report += f"- {technique}\n"
            report += "\n"
    
    # Add personalized coaching
    report += f"\n## 🎓 PERSONALIZED COACHING\n\n"
    report += f"**Focus Area:** {coaching['focus']}\n"
    report += f"**Immediate Priority:** {coaching['immediate_focus']}\n"
    report += f"**Recommended Time Investment:** {coaching['time_investment']}\n\n"
    
    report += "**Priority Skills to Develop:**\n"
    for skill in coaching['priority_skills']:
        report += f"- {skill}\n"
    
    return report

if __name__ == "__main__":
    # Test the smart feedback generator
    print("🧠 Testing Smart Feedback Generator...")
    
    generator = SmartFeedbackGenerator()
    
    sample_text = """
    We may potentially implement a system that could improve learning outcomes.
    The methodology was designed to be comprehensive. Data will be collected
    through various means and analysis might reveal significant insights.
    """
    
    feedback = generator.generate_personalized_feedback(
        text=sample_text,
        funder_theme="tetfund", 
        current_score=45.0,
        target_score=75.0,
        user_expertise="intermediate"
    )
    
    report = format_comprehensive_report(feedback, 45.0)
    print(report)