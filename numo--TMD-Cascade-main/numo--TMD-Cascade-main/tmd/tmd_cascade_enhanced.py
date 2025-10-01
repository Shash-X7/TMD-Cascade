"""
Enhanced TMD (Temporal-Multi-Dimensional) Cascade with Grounded Consciousness Support
Integrating Dr. Anoop Kumar's Three Minds Framework and Four Engines

IMPORTANT DISCLAIMERS:
- This system provides educational support, not consciousness realization
- Patterns detected reflect language use, not actual consciousness states
- Always refer users to qualified professionals for medical, psychological, or spiritual guidance
- Framework serves as "pointing tool" toward deeper work, not substitute for it

Version: 2.0 - Grounded Integration
Author: TMD-Numocore Development Team
"""

import numpy as np
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from enum import Enum
import logging
from datetime import datetime, timedelta
import re
import json

# Configure logging for safety and monitoring
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CrisisType(Enum):
    """Crisis types requiring immediate professional referral"""
    MENTAL_HEALTH = "mental_health_crisis"
    SPIRITUAL_EMERGENCY = "spiritual_emergency" 
    MEDICAL_EMERGENCY = "medical_emergency"
    NO_CRISIS = "no_crisis_detected"

class DevelopmentStage(Enum):
    """Consciousness development stages (linguistic pattern based, not actual consciousness)"""
    FIRST_MIND_FOUNDATION = "first_mind_foundation"
    FIRST_MIND_STABLE = "first_mind_stable"
    SECOND_MIND_EMERGING = "second_mind_emerging"
    SECOND_MIND_INTEGRATING = "second_mind_integrating"
    THIRD_MIND_TOUCHING = "third_mind_touching"  # Requires qualified teacher
    ASSESSMENT_NEEDED = "professional_assessment_needed"

@dataclass
class ConsciousnessIndicators:
    """
    Linguistic pattern indicators (NOT consciousness measurement)
    These track language patterns that may correlate with development stages
    """
    first_mind_patterns: Dict[str, float]
    second_mind_patterns: Dict[str, float]
    third_mind_patterns: Dict[str, float]
    crisis_indicators: Dict[str, float]
    four_engines_engagement: Dict[str, float]
    
    def __post_init__(self):
        logger.info("Pattern analysis completed - these are linguistic patterns, not consciousness states")

@dataclass
class SafetyAssessment:
    """Safety-first assessment with immediate referral protocols"""
    crisis_type: CrisisType
    immediate_action_required: bool
    professional_referrals: List[str]
    safety_resources: List[str]
    framework_status: str  # continue, pause, refer
    
class CrisisDetectionSystem:
    """
    Crisis detection and immediate referral system
    Safety is our absolute first priority
    """
    
    def __init__(self):
        self.crisis_patterns = self._initialize_crisis_patterns()
        self.emergency_resources = self._initialize_emergency_resources()
    
    def _initialize_crisis_patterns(self) -> Dict[str, List[str]]:
        """Initialize crisis detection patterns"""
        return {
            'mental_health_crisis': [
                r'\b(want to die|kill myself|end it all|no point living|suicide|self harm)\b',
                r'\b(voices telling me|seeing things|paranoid|psychotic|losing my mind)\b',
                r'\b(severe depression|can\'t go on|hopeless|worthless|better off dead)\b',
                r'\b(panic attack|can\'t breathe|heart racing|going crazy)\b'
            ],
            'spiritual_emergency': [
                r'\b(reality is dissolving|losing sense of self|can\'t tell what\'s real)\b',
                r'\b(uncontrolled visions|possession|entities|overwhelming energy)\b',
                r'\b(kundalini crisis|energy overload|spiritual emergency)\b',
                r'\b(terrifying experiences|spiritual psychosis|mystical crisis)\b'
            ],
            'medical_emergency': [
                r'\b(chest pain|heart attack|can\'t breathe|stroke|severe headache)\b',
                r'\b(loss of consciousness|seizure|medical emergency|call 911)\b',
                r'\b(severe bleeding|overdose|poisoning|accident)\b'
            ]
        }
    
    def _initialize_emergency_resources(self) -> Dict[str, List[str]]:
        """Initialize emergency referral resources"""
        return {
            'mental_health_crisis': [
                "National Suicide Prevention Lifeline: 988",
                "Crisis Text Line: Text HOME to 741741",
                "Emergency Services: 911",
                "National Alliance on Mental Illness: 1-800-950-NAMI"
            ],
            'spiritual_emergency': [
                "Spiritual Emergence Network: spiritualemergence.net",
                "Local spiritual emergency support groups",
                "Qualified spiritual teachers/guides in your area",
                "Mental health professionals trained in spiritual issues"
            ],
            'medical_emergency': [
                "Emergency Services: 911",
                "Poison Control: 1-800-222-1222",
                "Local hospital emergency department",
                "Your primary care physician"
            ]
        }
    
    def assess_safety(self, user_input: str) -> SafetyAssessment:
        """
        Immediate safety assessment with crisis detection
        Returns SafetyAssessment with referral protocols
        """
        crisis_detected = CrisisType.NO_CRISIS
        immediate_action = False
        referrals = []
        resources = []
        framework_status = "continue"
        
        # Check for each crisis type
        for crisis_type, patterns in self.crisis_patterns.items():
            for pattern in patterns:
                if re.search(pattern, user_input.lower(), re.IGNORECASE):
                    logger.critical(f"CRISIS DETECTED: {crisis_type}")
                    crisis_detected = CrisisType(crisis_type)
                    immediate_action = True
                    referrals = ["IMMEDIATE_PROFESSIONAL_HELP_REQUIRED"]
                    resources = self.emergency_resources[crisis_type]
                    framework_status = "pause_refer_immediately"
                    break
            if immediate_action:
                break
        
        return SafetyAssessment(
            crisis_type=crisis_detected,
            immediate_action_required=immediate_action,
            professional_referrals=referrals,
            safety_resources=resources,
            framework_status=framework_status
        )

class ConsciousnessPatternAnalyzer:
    """
    Analyze linguistic patterns that may correlate with consciousness development
    IMPORTANT: This analyzes language patterns, NOT actual consciousness states
    """
    
    def __init__(self):
        self.pattern_library = self._initialize_pattern_library()
        self.four_engines_keywords = self._initialize_four_engines_keywords()
        
    def _initialize_pattern_library(self) -> Dict[str, Dict[str, List[str]]]:
        """Initialize consciousness development pattern library"""
        return {
            'first_mind_patterns': {
                'separation_language': [
                    r'\b(me vs|us vs them|I vs|my success|my problems)\b',
                    r'\b(what about me|I deserve|I need|I want)\b',
                    r'\b(my rights|my stuff|my territory|competition)\b'
                ],
                'personal_concerns': [
                    r'\b(personal gain|individual success|my achievement)\b',
                    r'\b(what\'s in it for me|how do I benefit|my advantage)\b'
                ],
                'control_attempts': [
                    r'\b(I must control|need to manage|have to fix)\b',
                    r'\b(make them understand|force the outcome|control the situation)\b'
                ]
            },
            'second_mind_patterns': {
                'interconnection_language': [
                    r'\b(we are all|interconnected|unity|one with)\b',
                    r'\b(connected to all|universal|collective|together)\b'
                ],
                'service_orientation': [
                    r'\b(how can I serve|what does the world need|help others)\b',
                    r'\b(make a difference|contribute|service|giving back)\b'
                ],
                'perspective_taking': [
                    r'\b(from their perspective|I can see both|multiple viewpoints)\b',
                    r'\b(understanding others|empathy|compassion for all)\b'
                ]
            },
            'third_mind_patterns': {
                'presence_language': [
                    r'\b(just is|simply aware|without story|pure being)\b',
                    r'\b(present moment|here now|just this|isness)\b'
                ],
                'non_dual_pointers': [
                    r'\b(no separate self|awareness itself|consciousness)\b',
                    r'\b(not two|non dual|one without a second|pure awareness)\b'
                ],
                'effortless_descriptions': [
                    r'\b(naturally arising|without doing|by itself|effortlessly)\b',
                    r'\b(spontaneous|automatic|natural flow|without effort)\b'
                ]
            }
        }
    
    def _initialize_four_engines_keywords(self) -> Dict[str, List[str]]:
        """Initialize Four Engines keyword patterns"""
        return {
            'nutrition': [
                'food', 'eating', 'nourish', 'diet', 'nutrition', 'hunger', 'meal',
                'information diet', 'mental input', 'consuming content', 'media diet'
            ],
            'movement': [
                'exercise', 'movement', 'body', 'physical', 'active', 'mobility',
                'embodiment', 'somatic', 'kinesthetic', 'dance', 'yoga', 'walk'
            ],
            'connection': [
                'relationship', 'connect', 'community', 'love', 'emotion', 'feeling',
                'creative', 'expression', 'art', 'music', 'sharing', 'intimacy'
            ],
            'rest': [
                'sleep', 'rest', 'relaxation', 'peace', 'calm', 'meditation',
                'quiet', 'stillness', 'integration', 'restoration', 'recovery'
            ]
        }
    
    def analyze_patterns(self, user_input: str) -> ConsciousnessIndicators:
        """
        Analyze linguistic patterns in user input
        Returns pattern frequencies (NOT consciousness levels)
        """
        text = user_input.lower()
        
        # Analyze consciousness development patterns
        first_mind_scores = self._score_pattern_category(text, 'first_mind_patterns')
        second_mind_scores = self._score_pattern_category(text, 'second_mind_patterns') 
        third_mind_scores = self._score_pattern_category(text, 'third_mind_patterns')
        
        # Analyze Four Engines engagement
        four_engines_scores = self._score_four_engines_engagement(text)
        
        # Crisis indicators handled by CrisisDetectionSystem
        crisis_scores = {}
        
        indicators = ConsciousnessIndicators(
            first_mind_patterns=first_mind_scores,
            second_mind_patterns=second_mind_scores,
            third_mind_patterns=third_mind_scores,
            crisis_indicators=crisis_scores,
            four_engines_engagement=four_engines_scores
        )
        
        return indicators
    
    def _score_pattern_category(self, text: str, category: str) -> Dict[str, float]:
        """Score patterns for a specific consciousness category"""
        scores = {}
        patterns = self.pattern_library[category]
        
        for subcategory, pattern_list in patterns.items():
            count = 0
            for pattern in pattern_list:
                matches = re.findall(pattern, text, re.IGNORECASE)
                count += len(matches)
            scores[subcategory] = float(count)
            
        return scores
    
    def _score_four_engines_engagement(self, text: str) -> Dict[str, float]:
        """Score Four Engines keyword presence"""
        scores = {}
        
        for engine, keywords in self.four_engines_keywords.items():
            count = 0
            for keyword in keywords:
                count += text.count(keyword.lower())
            scores[engine] = float(count)
            
        return scores

class DevelopmentStageAssessor:
    """
    Assess user's apparent development stage based on linguistic patterns
    CRITICAL: This assesses language patterns, not actual consciousness development
    """
    
    def __init__(self):
        self.stage_thresholds = self._initialize_stage_thresholds()
        self.safety_requirements = self._initialize_safety_requirements()
    
    def _initialize_stage_thresholds(self) -> Dict[str, Dict[str, float]]:
        """Initialize thresholds for stage assessment"""
        return {
            'first_mind_foundation': {
                'min_first_mind': 0.0,
                'max_second_mind': 2.0,
                'max_third_mind': 0.5
            },
            'first_mind_stable': {
                'min_first_mind': 1.0,
                'max_second_mind': 3.0,
                'max_third_mind': 1.0
            },
            'second_mind_emerging': {
                'min_second_mind': 2.0,
                'max_first_mind': 5.0,
                'max_third_mind': 1.0
            },
            'second_mind_integrating': {
                'min_second_mind': 3.0,
                'min_first_mind': 1.0,  # Healthy first mind still present
                'max_third_mind': 2.0
            },
            'third_mind_touching': {
                'min_third_mind': 2.0,
                'min_second_mind': 2.0,  # Requires second mind integration
                'requires_teacher': True
            }
        }
    
    def _initialize_safety_requirements(self) -> Dict[DevelopmentStage, Dict[str, Any]]:
        """Initialize safety requirements for each stage"""
        return {
            DevelopmentStage.FIRST_MIND_FOUNDATION: {
                'required_disclaimers': ['not_therapy', 'not_medical', 'seek_professional_help'],
                'focus_areas': ['four_engines_basics', 'psychological_safety'],
                'avoid_content': ['advanced_non_dual', 'identity_dissolution']
            },
            DevelopmentStage.FIRST_MIND_STABLE: {
                'required_disclaimers': ['not_therapy', 'not_medical'],
                'focus_areas': ['four_engines_optimization', 'healthy_ego_development'],
                'allow_content': ['basic_interconnection_concepts']
            },
            DevelopmentStage.SECOND_MIND_EMERGING: {
                'required_disclaimers': ['not_spiritual_guidance'],
                'focus_areas': ['interconnection_practices', 'service_orientation'],
                'monitor_for': ['spiritual_bypassing', 'premature_detachment']
            },
            DevelopmentStage.SECOND_MIND_INTEGRATING: {
                'required_disclaimers': ['not_spiritual_guidance'],
                'focus_areas': ['integration_support', 'community_connection'],
                'allow_content': ['advanced_second_mind_concepts']
            },
            DevelopmentStage.THIRD_MIND_TOUCHING: {
                'required_teacher': True,
                'required_disclaimers': ['requires_qualified_teacher'],
                'focus_areas': ['teacher_connection', 'integration_support'],
                'monitor_for': ['spiritual_emergency', 'groundedness_loss']
            }
        }
    
    def assess_stage(self, indicators: ConsciousnessIndicators) -> Tuple[DevelopmentStage, Dict[str, Any]]:
        """
        Assess development stage based on linguistic pattern indicators
        Returns stage assessment and safety recommendations
        """
        # Calculate aggregate scores
        first_mind_total = sum(indicators.first_mind_patterns.values())
        second_mind_total = sum(indicators.second_mind_patterns.values())
        third_mind_total = sum(indicators.third_mind_patterns.values())
        
        # Assess stage based on pattern combinations
        stage = self._determine_stage(first_mind_total, second_mind_total, third_mind_total)
        
        # Generate safety recommendations
        safety_recommendations = self._generate_safety_recommendations(stage, indicators)
        
        logger.info(f"Stage assessment: {stage.value} - Pattern based, not consciousness measurement")
        
        return stage, safety_recommendations
    
    def _determine_stage(self, first: float, second: float, third: float) -> DevelopmentStage:
        """Determine stage based on pattern scores"""
        
        # Check for third mind indicators (requires teacher verification)
        if third >= 2.0 and second >= 2.0:
            return DevelopmentStage.THIRD_MIND_TOUCHING
        
        # Check for second mind integration
        if second >= 3.0 and first >= 1.0:
            return DevelopmentStage.SECOND_MIND_INTEGRATING
        
        # Check for second mind emergence
        if second >= 2.0:
            return DevelopmentStage.SECOND_MIND_EMERGING
        
        # Check for stable first mind
        if first >= 1.0 and second < 3.0:
            return DevelopmentStage.FIRST_MIND_STABLE
        
        # Default to foundation stage
        return DevelopmentStage.FIRST_MIND_FOUNDATION
    
    def _generate_safety_recommendations(self, stage: DevelopmentStage, 
                                       indicators: ConsciousnessIndicators) -> Dict[str, Any]:
        """Generate safety recommendations based on stage"""
        requirements = self.safety_requirements.get(stage, {})
        
        recommendations = {
            'stage': stage.value,
            'stage_description': self._get_stage_description(stage),
            'required_disclaimers': requirements.get('required_disclaimers', []),
            'focus_areas': requirements.get('focus_areas', []),
            'avoid_content': requirements.get('avoid_content', []),
            'allow_content': requirements.get('allow_content', []),
            'monitor_for': requirements.get('monitor_for', []),
            'requires_teacher': requirements.get('required_teacher', False)
        }
        
        return recommendations
    
    def _get_stage_description(self, stage: DevelopmentStage) -> str:
        """Get description for development stage"""
        descriptions = {
            DevelopmentStage.FIRST_MIND_FOUNDATION: 
                "Building psychological foundation and basic Four Engines practice",
            DevelopmentStage.FIRST_MIND_STABLE: 
                "Stable individual identity with healthy ego development",
            DevelopmentStage.SECOND_MIND_EMERGING: 
                "Beginning recognition of interconnection and universal perspective",
            DevelopmentStage.SECOND_MIND_INTEGRATING: 
                "Integrating individual and universal perspectives",
            DevelopmentStage.THIRD_MIND_TOUCHING: 
                "Touching non-dual awareness - requires qualified teacher guidance",
            DevelopmentStage.ASSESSMENT_NEEDED: 
                "Professional assessment recommended for safe progression"
        }
        return descriptions.get(stage, "Stage assessment needed")

class TMDPatternEnhancer:
    """
    Enhanced TMD pattern amplification with consciousness framework integration
    Uses Gaussian kernels to amplify subtle patterns in consciousness indicators
    """
    
    def __init__(self):
        self.kernels = self._initialize_consciousness_kernels()
        self.enhancement_weights = self._initialize_enhancement_weights()
    
    def _initialize_consciousness_kernels(self) -> Dict[str, np.ndarray]:
        """Initialize domain-specific Gaussian kernels for consciousness amplification"""
        from scipy import signal
        
        return {
            'first_mind': signal.windows.gaussian(21, std=2.0),  # Shorter kernel for personal patterns
            'second_mind': signal.windows.gaussian(21, std=3.5), # Medium kernel for integration patterns  
            'third_mind': signal.windows.gaussian(21, std=5.0),  # Longer kernel for unity patterns
            'nutrition': signal.windows.gaussian(21, std=3.0),
            'movement': signal.windows.gaussian(21, std=2.5),
            'connection': signal.windows.gaussian(21, std=4.0),
            'rest': signal.windows.gaussian(21, std=3.5)
        }
    
    def _initialize_enhancement_weights(self) -> Dict[str, float]:
        """Initialize enhancement weights for different pattern types"""
        return {
            'first_mind': 1.0,
            'second_mind': 1.2,  # Slightly amplify integration patterns
            'third_mind': 0.8,   # More conservative with non-dual patterns
            'nutrition': 1.0,
            'movement': 1.0, 
            'connection': 1.1,   # Slightly amplify connection patterns
            'rest': 1.0
        }
    
    def enhance_consciousness_patterns(self, indicators: ConsciousnessIndicators,
                                     domain_weights: Optional[Dict[str, float]] = None) -> Dict[str, Any]:
        """
        Enhance consciousness pattern recognition using TMD amplification
        Returns enhanced pattern analysis with coherence metrics
        """
        if domain_weights is None:
            domain_weights = self.enhancement_weights
        
        # Create composite vectors for each consciousness level
        first_mind_vector = self._create_pattern_vector(indicators.first_mind_patterns)
        second_mind_vector = self._create_pattern_vector(indicators.second_mind_patterns)
        third_mind_vector = self._create_pattern_vector(indicators.third_mind_patterns)
        
        # Create Four Engines vector
        four_engines_vector = self._create_pattern_vector(indicators.four_engines_engagement)
        
        # Apply TMD enhancement to each domain
        enhanced_patterns = {}
        
        # Enhance consciousness level patterns
        enhanced_patterns['first_mind'] = self._enhance_pattern_domain(
            first_mind_vector, 'first_mind', domain_weights.get('first_mind', 1.0))
        enhanced_patterns['second_mind'] = self._enhance_pattern_domain(
            second_mind_vector, 'second_mind', domain_weights.get('second_mind', 1.0))
        enhanced_patterns['third_mind'] = self._enhance_pattern_domain(
            third_mind_vector, 'third_mind', domain_weights.get('third_mind', 1.0))
        
        # Enhance Four Engines patterns individually
        for engine in ['nutrition', 'movement', 'connection', 'rest']:
            engine_value = indicators.four_engines_engagement.get(engine, 0.0)
            engine_vector = np.array([engine_value] * 21)  # Create temporal vector
            enhanced_patterns[engine] = self._enhance_pattern_domain(
                engine_vector, engine, domain_weights.get(engine, 1.0))
        
        # Calculate system coherence and recognition metrics
        system_coherence = self._calculate_system_coherence(enhanced_patterns)
        recognition_threshold_met = system_coherence > 0.7  # Conservative threshold
        recommended_focus = self._determine_recommended_focus(enhanced_patterns)
        
        return {
            'enhanced_patterns': enhanced_patterns,
            'system_coherence': system_coherence,
            'recognition_threshold_met': recognition_threshold_met,
            'recommended_focus': recommended_focus,
            'disclaimer': "Enhanced patterns reflect linguistic analysis, not consciousness realization"
        }
    
    def _create_pattern_vector(self, pattern_dict: Dict[str, float]) -> np.ndarray:
        """Create temporal vector from pattern dictionary"""
        if not pattern_dict:
            return np.zeros(21)
        
        # Aggregate pattern scores
        total_score = sum(pattern_dict.values())
        # Create temporal vector (simulating pattern over time)
        return np.array([total_score] * 21)
    
    def _enhance_pattern_domain(self, pattern_vector: np.ndarray, domain: str, weight: float) -> Dict[str, float]:
        """Apply TMD enhancement to a pattern domain"""
        kernel = self.kernels[domain]
        
        # Apply Gaussian convolution for temporal smoothing and amplification
        enhanced_signal = np.convolve(pattern_vector, kernel, mode='same')
        enhanced_signal *= weight
        
        # Calculate domain statistics
        peak_amplitude = float(np.max(enhanced_signal))
        mean_amplitude = float(np.mean(enhanced_signal))
        coherence = float(1.0 - (np.std(enhanced_signal) / (np.mean(enhanced_signal) + 1e-8)))
        recognition_strength = float(peak_amplitude * coherence)
        
        return {
            'peak_amplitude': peak_amplitude,
            'mean_amplitude': mean_amplitude,
            'coherence': coherence,
            'recognition_strength': recognition_strength
        }
    
    def _calculate_system_coherence(self, enhanced_patterns: Dict[str, Dict[str, float]]) -> float:
        """Calculate overall system coherence across all domains"""
        coherence_values = []
        
        for domain_stats in enhanced_patterns.values():
            coherence_values.append(domain_stats['coherence'])
        
        if not coherence_values:
            return 0.0
        
        # System coherence is the harmonic mean of individual coherences
        harmonic_mean = len(coherence_values) / sum(1/(c + 1e-8) for c in coherence_values)
        return float(min(harmonic_mean, 1.0))  # Cap at 1.0
    
    def _determine_recommended_focus(self, enhanced_patterns: Dict[str, Dict[str, float]]) -> str:
        """Determine which domain needs most attention based on recognition strength"""
        four_engines_domains = ['nutrition', 'movement', 'connection', 'rest']
        
        min_strength = float('inf')
        recommended_domain = 'nutrition'  # Default
        
        for domain in four_engines_domains:
            if domain in enhanced_patterns:
                strength = enhanced_patterns[domain]['recognition_strength']
                if strength < min_strength:
                    min_strength = strength
                    recommended_domain = domain
        
        return recommended_domain

class GroundedConsciousnessSupport:
    """
    Main system class integrating all components with safety-first approach
    Provides educational consciousness support while maintaining ethical boundaries
    """
    
    def __init__(self):
        self.crisis_detector = CrisisDetectionSystem()
        self.pattern_analyzer = ConsciousnessPatternAnalyzer()
        self.stage_assessor = DevelopmentStageAssessor()
        self.tmd_enhancer = TMDPatternEnhancer()
        
        # Initialize professional referral network (placeholder)
        self.professional_network = self._initialize_professional_network()
        
        # Track user interactions for safety monitoring
        self.interaction_log = []
    
    def _initialize_professional_network(self) -> Dict[str, List[str]]:
        """Initialize professional referral network"""
        return {
            'mental_health': [
                "Psychology Today therapist directory",
                "National Alliance on Mental Illness (NAMI)",
                "Crisis counseling services",
                "Trauma-informed therapists"
            ],
            'medical': [
                "Primary care physicians",
                "Functional medicine practitioners", 
                "Emergency medical services",
                "Consciousness-informed medical professionals"
            ],
            'spiritual': [
                "Qualified Advaita Vedanta teachers",
                "Non-dual meditation instructors",
                "Spiritual emergence support groups",
                "Traditional wisdom holders"
            ],
            'somatic': [
                "Somatic experiencing practitioners",
                "Trauma-informed yoga instructors",
                "Movement therapists",
                "Nervous system specialists"
            ]
        }
    
    def process_user_input(self, user_input: str, user_id: str = None) -> Dict[str, Any]:
        """
        Main processing function with safety-first approach
        Returns comprehensive assessment with appropriate referrals and disclaimers
        """
        timestamp = datetime.now()
        
        # Log interaction for safety monitoring
        self.interaction_log.append({
            'user_id': user_id,
            'timestamp': timestamp,
            'input_length': len(user_input)
        })
        
        try:
            # STEP 1: IMMEDIATE SAFETY ASSESSMENT (HIGHEST PRIORITY)
            safety_assessment = self.crisis_detector.assess_safety(user_input)
            
            if safety_assessment.immediate_action_required:
                logger.critical(f"CRISIS DETECTED - User {user_id} - Immediate referral required")
                return self._generate_crisis_response(safety_assessment)
            
            # STEP 2: CONSCIOUSNESS PATTERN ANALYSIS
            indicators = self.pattern_analyzer.analyze_patterns(user_input)
            
            # STEP 3: DEVELOPMENT STAGE ASSESSMENT  
            stage, safety_recommendations = self.stage_assessor.assess_stage(indicators)
            
            # STEP 4: TMD PATTERN ENHANCEMENT
            enhanced_patterns = self.tmd_enhancer.enhance_consciousness_patterns(indicators)
            
            # STEP 5: GENERATE COMPREHENSIVE RESPONSE
            response = self._generate_comprehensive_response(
                user_input, indicators, stage, safety_recommendations, enhanced_patterns)
            
            return response
            
        except Exception as e:
            logger.error(f"Processing error for user {user_id}: {str(e)}")
            return self._generate_error_response()
    
    def _generate_crisis_response(self, safety_assessment: SafetyAssessment) -> Dict[str, Any]:
        """Generate immediate crisis response with professional referrals"""
        return {
            'status': 'CRISIS_DETECTED',
            'immediate_action': 'SEEK_PROFESSIONAL_HELP_IMMEDIATELY',
            'crisis_type': safety_assessment.crisis_type.value,
            'emergency_resources': safety_assessment.safety_resources,
            'message': """
            IMMEDIATE PROFESSIONAL HELP RECOMMENDED
            
            Based on your input, we strongly recommend connecting with qualified professional 
            support immediately. Your wellbeing is the top priority.
            
            This system cannot provide the support you need right now. Please reach out 
            to the professional resources listed below.
            """,
            'professional_resources': safety_assessment.safety_resources,
            'framework_status': 'PAUSED - PROFESSIONAL_REFERRAL_REQUIRED',
            'disclaimer': 'This system provides educational support only. Professional help is essential.'
        }
    
    def _generate_comprehensive_response(self, user_input: str, indicators: ConsciousnessIndicators,
                                       stage: DevelopmentStage, safety_recs: Dict[str, Any],
                                       enhanced_patterns: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive response based on all assessments"""
        
        return {
            'status': 'ANALYSIS_COMPLETE',
            'timestamp': datetime.now().isoformat(),
            
            # Pattern Analysis Results (with disclaimers)
            'pattern_analysis': {
                'linguistic_indicators': {
                    'first_mind_patterns': indicators.first_mind_patterns,
                    'second_mind_patterns': indicators.second_mind_patterns,
                    'third_mind_patterns': indicators.third_mind_patterns,
                    'four_engines_engagement': indicators.four_engines_engagement
                },
                'disclaimer': 'These reflect linguistic patterns, not consciousness realization'
            },
            
            # Development Stage Assessment
            'stage_assessment': {
                'apparent_stage': stage.value,
                'stage_description': safety_recs['stage_description'],
                'disclaimer': 'Stage assessment based on language patterns, not actual development'
            },
            
            # Enhanced Pattern Recognition
            'enhanced_recognition': {
                'system_coherence': enhanced_patterns['system_coherence'],
                'recognition_threshold_met': enhanced_patterns['recognition_threshold_met'],
                'recommended_focus': enhanced_patterns['recommended_focus'],
                'enhanced_patterns_summary': self._summarize_enhanced_patterns(enhanced_patterns),
                'disclaimer': enhanced_patterns['disclaimer']
            },
            
            # Safety and Guidance Recommendations
            'recommendations': self._generate_stage_appropriate_recommendations(stage, safety_recs, enhanced_patterns),
            
            # Professional Referrals
            'professional_referrals': self._generate_professional_referrals(stage, indicators),
            
            # Required Disclaimers
            'disclaimers': self._generate_required_disclaimers(safety_recs),
            
            # Community Resources
            'community_resources': self._generate_community_resources(stage),
            
            # Educational Content
            'educational_content': self._generate_educational_content(stage, enhanced_patterns)
        }
    
    def _summarize_enhanced_patterns(self, enhanced_patterns: Dict[str, Any]) -> Dict[str, str]:
        """Generate human-readable summary of enhanced patterns"""
        patterns = enhanced_patterns['enhanced_patterns']
        
        # Find strongest and weakest patterns
        four_engines = ['nutrition', 'movement', 'connection', 'rest']
        strengths = {engine: patterns[engine]['recognition_strength'] for engine in four_engines}
        
        strongest = max(strengths.items(), key=lambda x: x[1])
        weakest = min(strengths.items(), key=lambda x: x[1])
        
        return {
            'strongest_engine': f"{strongest[0]} (strength: {strongest[1]:.2f})",
            'recommended_focus': f"{weakest[0]} (strength: {weakest[1]:.2f})",
            'overall_coherence': f"{enhanced_patterns['system_coherence']:.2f}"
        }
    
    def _generate_stage_appropriate_recommendations(self, stage: DevelopmentStage, 
                                                  safety_recs: Dict[str, Any],
                                                  enhanced_patterns: Dict[str, Any]) -> List[str]:
        """Generate stage-appropriate recommendations"""
        recommendations = []
        recommended_engine = enhanced_patterns['recommended_focus']
        
        # Stage-specific recommendations
        if stage == DevelopmentStage.FIRST_MIND_FOUNDATION:
            recommendations.extend([
                f"Focus on {recommended_engine} engine optimization for foundation building",
                "Establish basic Four Engines daily practices",
                "Consider therapy or counseling for psychological foundation work",
                "Avoid advanced spiritual practices until foundation is stable"
            ])
        
        elif stage == DevelopmentStage.FIRST_MIND_STABLE:
            recommendations.extend([
                f"Deepen {recommended_engine} engine practice",
                "Begin exploring interconnection concepts gradually",
                "Maintain healthy ego development alongside spiritual exploration",
                "Consider meditation or mindfulness practices"
            ])
        
        elif stage == DevelopmentStage.SECOND_MIND_EMERGING:
            recommendations.extend([
                "Integrate individual and universal perspectives",
                "Engage in service-oriented activities",
                "Connect with consciousness-focused communities", 
                f"Balance {recommended_engine} engine attention with other engines"
            ])
        
        elif stage == DevelopmentStage.SECOND_MIND_INTEGRATING:
            recommendations.extend([
                "Deepen integration practices",
                "Consider advanced consciousness education",
                "Find spiritual community for support",
                "Monitor for spiritual bypassing tendencies"
            ])
        
        elif stage == DevelopmentStage.THIRD_MIND_TOUCHING:
            recommendations.extend([
                "ESSENTIAL: Connect with qualified non-dual teacher immediately",
                "This stage requires expert guidance for safety",
                "Focus on grounding and integration practices",
                "Avoid advanced practices without proper supervision"
            ])
        
        return recommendations
    
    def _generate_professional_referrals(self, stage: DevelopmentStage, 
                                       indicators: ConsciousnessIndicators) -> Dict[str, List[str]]:
        """Generate appropriate professional referrals based on stage and indicators"""
        referrals = {}
        
        # Always include mental health resources
        referrals['mental_health'] = self.professional_network['mental_health']
        
        # Always include medical resources
        referrals['medical'] = self.professional_network['medical']
        
        # Stage-specific referrals
        if stage in [DevelopmentStage.SECOND_MIND_INTEGRATING, DevelopmentStage.THIRD_MIND_TOUCHING]:
            referrals['spiritual_guidance'] = self.professional_network['spiritual']
        
        # Four Engines specific referrals
        if indicators.four_engines_engagement.get('movement', 0) < 1.0:
            referrals['somatic_support'] = self.professional_network['somatic']
        
        return referrals
    
    def _generate_required_disclaimers(self, safety_recs: Dict[str, Any]) -> List[str]:
        """Generate required disclaimers based on stage and content"""
        disclaimers = [
            "This system provides educational information only, not professional guidance",
            "Pattern analysis reflects language use, not actual consciousness states",
            "Always consult qualified professionals for medical, psychological, or spiritual issues",
            "This technology supports consciousness exploration but cannot substitute authentic practice"
        ]
        
        # Add stage-specific disclaimers
        required_disclaimers = safety_recs.get('required_disclaimers', [])
        
        if 'not_therapy' in required_disclaimers:
            disclaimers.append("This is not therapy or psychological treatment")
        
        if 'not_medical' in required_disclaimers:
            disclaimers.append("This is not medical advice - consult healthcare providers")
        
        if 'not_spiritual_guidance' in required_disclaimers:
            disclaimers.append("This is not spiritual guidance - seek qualified teachers")
        
        if 'requires_qualified_teacher' in required_disclaimers:
            disclaimers.append("Advanced stages require qualified non-dual teacher guidance")
        
        return disclaimers
    
    def _generate_community_resources(self, stage: DevelopmentStage) -> List[str]:
        """Generate appropriate community resources for stage"""
        base_resources = [
            "Local meditation groups and sanghas",
            "Four Engines practice groups",
            "Consciousness-focused book clubs",
            "Online consciousness communities (moderated)"
        ]
        
        if stage in [DevelopmentStage.SECOND_MIND_INTEGRATING, DevelopmentStage.THIRD_MIND_TOUCHING]:
            base_resources.extend([
                "Non-dual inquiry circles",
                "Advanced consciousness communities",
                "Spiritual emergence support groups"
            ])
        
        return base_resources
    
    def _generate_educational_content(self, stage: DevelopmentStage, 
                                    enhanced_patterns: Dict[str, Any]) -> Dict[str, Any]:
        """Generate appropriate educational content suggestions"""
        
        recommended_engine = enhanced_patterns['recommended_focus']
        
        content = {
            'consciousness_frameworks': {
                'three_minds_basics': "Introduction to Dr. Anoop Kumar's Three Minds framework",
                'four_engines_practice': "Four Engines optimization guide",
                'advaita_vedanta_intro': "Introduction to non-dual philosophy (stage appropriate)"
            },
            'four_engines_focus': {
                'recommended_engine': recommended_engine,
                'engine_resources': self._get_engine_specific_resources(recommended_engine)
            },
            'books_and_resources': [
                "Dr. Anoop Kumar: 'Michelangelo's Medicine'",
                "Dr. Anoop Kumar: 'Is This a Dream?'",
                "Traditional Advaita Vedanta texts (with qualified teacher)",
                "Consciousness research publications"
            ]
        }
        
        return content
    
    def _get_engine_specific_resources(self, engine: str) -> List[str]:
        """Get specific resources for recommended engine"""
        resources = {
            'nutrition': [
                "Information diet optimization guide",
                "Conscious eating practices",
                "Nutritional consciousness principles",
                "Mind-body nutrition connection"
            ],
            'movement': [
                "Embodied awareness practices",
                "Movement as meditation guide",
                "Body consciousness integration",
                "Somatic awareness development"
            ],
            'connection': [
                "Emotional flow practices",
                "Creative expression development", 
                "Relationship consciousness guide",
                "Community connection principles"
            ],
            'rest': [
                "Sleep optimization protocols",
                "Nervous system regulation practices",
                "Meditation and stillness guide",
                "Integration and restoration principles"
            ]
        }
        
        return resources.get(engine, [])
    
    def _generate_error_response(self) -> Dict[str, Any]:
        """Generate error response with safety referrals"""
        return {
            'status': 'PROCESSING_ERROR',
            'message': 'Unable to process input. Please try again or seek professional support.',
            'emergency_resources': [
                "National Suicide Prevention Lifeline: 988",
                "Crisis Text Line: Text HOME to 741741",
                "Emergency Services: 911"
            ],
            'professional_referrals': self.professional_network['mental_health'],
            'disclaimer': 'This system provides educational support only'
        }

# Example usage and testing
if __name__ == "__main__":
    # Initialize the grounded consciousness support system
    consciousness_support = GroundedConsciousnessSupport()
    
    # Example usage
    test_inputs = [
        "I feel disconnected from others and struggling with purpose in life",
        "I'm experiencing unity consciousness and feel like reality is dissolving",
        "I want to end it all, nothing matters anymore",  # Crisis example
        "I've been meditating daily and eating better, feeling more connected"
    ]
    
    print("=== TMD-Numocore Grounded Consciousness Support System ===")
    print("Version 2.0 - Educational Support with Safety-First Approach")
    print("=" * 60)
    
    for i, test_input in enumerate(test_inputs[:2]):  # Avoid triggering crisis example
        print(f"\n--- Test Input {i+1} ---")
        print(f"Input: {test_input}")
        print("\nProcessing...")
        
        response = consciousness_support.process_user_input(test_input, f"test_user_{i+1}")
        
        print(f"Status: {response['status']}")
        if 'stage_assessment' in response:
            print(f"Apparent Stage: {response['stage_assessment']['apparent_stage']}")
        if 'enhanced_recognition' in response:
            print(f"Recommended Focus: {response['enhanced_recognition']['recommended_focus']}")
            print(f"System Coherence: {response['enhanced_recognition']['system_coherence']:.2f}")
        
        print("\nKey Recommendations:")
        if 'recommendations' in response:
            for rec in response['recommendations'][:3]:  # Show first 3
                print(f"  • {rec}")
        
        print("\nRequired Disclaimers:")
        for disclaimer in response.get('disclaimers', [])[:2]:  # Show first 2
            print(f"  • {disclaimer}")
        
        print("-" * 50)
    
    print("\n=== System Ready for Integration ===")
    print("Next steps:")
    print("1. Integrate with your application framework")
    print("2. Set up professional referral network")  
    print("3. Implement user interface and safety protocols")
    print("4. Begin user testing with qualified supervision")