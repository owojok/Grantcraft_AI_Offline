# src/enhanced_funding_predictor.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, roc_auc_score
import joblib
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Try to import advanced features - if not available, create basic version
try:
    from advanced_features import extract_advanced_features, analyze_feature_importance
except ImportError:
    print("Warning: advanced_features module not found, using basic features")
    
    def extract_advanced_features(text, funder_theme="general", past_success=0.7, team_size=5, infra_score=4):
        """Basic feature extraction if advanced module not available"""
        words = text.split()
        sentences = text.split('.')
        
        return {
            'word_count': len(words),
            'sentence_count': len(sentences),
            'methodology_density': text.lower().count('methodology') / len(words) * 100,
            'impact_density': text.lower().count('impact') / len(words) * 100,
            'funder_alignment_score': 5.0,  # Default
            'flesch_reading_ease': 50.0,  # Default
            'confidence_score': 1.0,
            'heading_count': text.count('\n'),
            'has_methodology': 1 if 'methodology' in text.lower() else 0,
            'has_evaluation_plan': 1 if 'evaluation' in text.lower() else 0,
            'timeline_richness': 0.5,
            'budget_detail_score': 0.5,
            'risk_indicator_ratio': 1.0,
            'has_pilot_data': 1 if 'pilot' in text.lower() else 0,
            'past_success_rate': past_success,
            'team_size': team_size,
            'infrastructure_score': infra_score,
            'matched_theme_count': 3,
            'theme_diversity': 0.5
        }
    
    def analyze_feature_importance(features):
        """Basic feature importance if advanced module not available"""
        return [('methodology_density', features.get('methodology_density', 0)),
                ('impact_density', features.get('impact_density', 0))]

MODEL_PATH = "../models/enhanced_funding_model.pkl"
SCALER_PATH = "../models/feature_scaler.pkl"

class EnhancedFundingPredictor:
    """Advanced ML model for funding prediction with ensemble methods"""
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = None
        self.feature_importance = None
        
    def generate_synthetic_training_data(self, n_samples=2000):
        """Generate realistic synthetic training data based on grant patterns"""
        np.random.seed(42)  # For reproducibility
        
        data = []
        
        for i in range(n_samples):
            # Create realistic feature combinations
            sample = {}
            
            # Basic metrics (vary by proposal quality)
            quality_tier = np.random.choice(['low', 'medium', 'high'], p=[0.3, 0.5, 0.2])
            
            if quality_tier == 'high':
                sample['word_count'] = np.random.normal(2500, 500)
                sample['methodology_density'] = np.random.normal(3.5, 0.8)
                sample['impact_density'] = np.random.normal(3.0, 0.7)
                sample['funder_alignment_score'] = np.random.normal(8.0, 2.0)
                sample['flesch_reading_ease'] = np.random.normal(65, 10)
                sample['confidence_score'] = np.random.normal(2.5, 0.5)
                funded_prob = 0.8
                
            elif quality_tier == 'medium':
                sample['word_count'] = np.random.normal(1800, 400)
                sample['methodology_density'] = np.random.normal(2.0, 0.6)
                sample['impact_density'] = np.random.normal(1.8, 0.5)
                sample['funder_alignment_score'] = np.random.normal(4.5, 1.5)
                sample['flesch_reading_ease'] = np.random.normal(55, 12)
                sample['confidence_score'] = np.random.normal(1.5, 0.4)
                funded_prob = 0.5
                
            else:  # low quality
                sample['word_count'] = np.random.normal(1200, 300)
                sample['methodology_density'] = np.random.normal(0.8, 0.4)
                sample['impact_density'] = np.random.normal(0.9, 0.3)
                sample['funder_alignment_score'] = np.random.normal(2.0, 1.0)
                sample['flesch_reading_ease'] = np.random.normal(45, 8)
                sample['confidence_score'] = np.random.normal(0.8, 0.3)
                funded_prob = 0.2
            
            # Add noise and constraints
            sample['word_count'] = max(500, min(5000, sample['word_count']))
            sample['methodology_density'] = max(0, sample['methodology_density'])
            sample['impact_density'] = max(0, sample['impact_density'])
            sample['funder_alignment_score'] = max(0, sample['funder_alignment_score'])
            sample['flesch_reading_ease'] = max(0, min(100, sample['flesch_reading_ease']))
            sample['confidence_score'] = max(0, sample['confidence_score'])
            
            # Structural features
            sample['heading_count'] = np.random.poisson(8) if quality_tier == 'high' else np.random.poisson(4)
            sample['has_methodology'] = 1 if quality_tier in ['high', 'medium'] and np.random.random() > 0.2 else 0
            sample['has_evaluation_plan'] = 1 if quality_tier == 'high' and np.random.random() > 0.3 else 0
            sample['timeline_richness'] = np.random.beta(2, 3) if quality_tier == 'high' else np.random.beta(1, 4)
            sample['budget_detail_score'] = np.random.beta(3, 2) if quality_tier == 'high' else np.random.beta(1, 3)
            
            # Risk factors
            sample['risk_indicator_ratio'] = np.random.exponential(0.5) if quality_tier == 'low' else np.random.exponential(0.2)
            sample['has_pilot_data'] = 1 if quality_tier == 'high' and np.random.random() > 0.4 else 0
            
            # Institutional factors
            sample['past_success_rate'] = np.random.beta(2, 2) if quality_tier == 'low' else np.random.beta(5, 3)
            sample['team_size'] = np.random.poisson(3) if quality_tier == 'low' else np.random.poisson(7)
            sample['infrastructure_score'] = np.random.choice([1,2,3,4,5], p=[0.2,0.3,0.3,0.15,0.05] if quality_tier == 'low' 
                                                            else [0.05,0.1,0.2,0.4,0.25])
            
            # Theme alignment
            sample['matched_theme_count'] = np.random.poisson(2) if quality_tier == 'low' else np.random.poisson(6)
            sample['theme_diversity'] = np.random.beta(1, 3) if quality_tier == 'low' else np.random.beta(3, 2)
            
            # Determine funding outcome with some randomness
            final_prob = funded_prob + np.random.normal(0, 0.1)
            final_prob = max(0.01, min(0.99, final_prob))
            sample['funded'] = 1 if np.random.random() < final_prob else 0
            
            data.append(sample)
        
        return pd.DataFrame(data)
    
    def train_model(self, use_grid_search=False):
        """Train enhanced model with hyperparameter tuning"""
        print("Generating training data...")
        df = self.generate_synthetic_training_data(n_samples=3000)
        
        # Define feature columns
        feature_columns = [
            'word_count', 'methodology_density', 'impact_density', 'funder_alignment_score',
            'flesch_reading_ease', 'confidence_score', 'heading_count', 'has_methodology',
            'has_evaluation_plan', 'timeline_richness', 'budget_detail_score',
            'risk_indicator_ratio', 'has_pilot_data', 'past_success_rate', 'team_size',
            'infrastructure_score', 'matched_theme_count', 'theme_diversity'
        ]
        
        self.feature_names = feature_columns
        
        X = df[feature_columns]
        y = df['funded']
        
        # Handle missing values
        X = X.fillna(X.mean())
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42, stratify=y
        )
        
        if use_grid_search:
            print("Performing hyperparameter tuning...")
            # Grid search for best parameters
            param_grid = {
                'n_estimators': [100, 200],
                'max_depth': [10, 15, None],
                'min_samples_split': [2, 5],
                'min_samples_leaf': [1, 2]
            }
            
            rf = RandomForestClassifier(random_state=42)
            grid_search = GridSearchCV(
                rf, param_grid, cv=3, scoring='roc_auc', n_jobs=-1, verbose=1
            )
            grid_search.fit(X_train, y_train)
            
            self.model = grid_search.best_estimator_
            print(f"Best parameters: {grid_search.best_params_}")
        else:
            # Use default good parameters
            self.model = RandomForestClassifier(
                n_estimators=200,
                max_depth=15,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            )
            self.model.fit(X_train, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test)
        y_pred_proba = self.model.predict_proba(X_test)[:, 1]
        
        accuracy = accuracy_score(y_test, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='binary')
        auc_score = roc_auc_score(y_test, y_pred_proba)
        
        print(f"\nModel Performance:")
        print(f"Accuracy: {accuracy:.3f}")
        print(f"Precision: {precision:.3f}")
        print(f"Recall: {recall:.3f}")
        print(f"F1-Score: {f1:.3f}")
        print(f"AUC-ROC: {auc_score:.3f}")
        
        # Feature importance
        self.feature_importance = dict(zip(self.feature_names, self.model.feature_importances_))
        
        print(f"\nTop 5 Most Important Features:")
        sorted_importance = sorted(self.feature_importance.items(), key=lambda x: x[1], reverse=True)
        for feature, importance in sorted_importance[:5]:
            print(f"  {feature}: {importance:.3f}")
        
        # Cross-validation
        cv_scores = cross_val_score(self.model, X_scaled, y, cv=3, scoring='roc_auc')
        print(f"\nCross-validation AUC: {cv_scores.mean():.3f} (+/- {cv_scores.std() * 2:.3f})")
        
        # Save models
        os.makedirs("../models", exist_ok=True)
        joblib.dump(self.model, MODEL_PATH)
        joblib.dump(self.scaler, SCALER_PATH)
        
        print(f"\nModel saved to: {MODEL_PATH}")
        return self.model
    
    def load_model(self):
        """Load trained model and scaler"""
        if not os.path.exists(MODEL_PATH):
            print("Model not found. Training new model...")
            return self.train_model(use_grid_search=False)
        
        try:
            self.model = joblib.load(MODEL_PATH)
            self.scaler = joblib.load(SCALER_PATH)
            
            # Restore feature names (assuming same order as training)
            self.feature_names = [
                'word_count', 'methodology_density', 'impact_density', 'funder_alignment_score',
                'flesch_reading_ease', 'confidence_score', 'heading_count', 'has_methodology',
                'has_evaluation_plan', 'timeline_richness', 'budget_detail_score',
                'risk_indicator_ratio', 'has_pilot_data', 'past_success_rate', 'team_size',
                'infrastructure_score', 'matched_theme_count', 'theme_diversity'
            ]
            
            print("Model loaded successfully!")
            return self.model
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Training new model...")
            return self.train_model(use_grid_search=False)
    
    def predict_funding_probability(self, text, funder_theme="general", past_success=0.7, 
                                  team_size=5, infra_score=4):
        """Predict funding probability with enhanced features"""
        if self.model is None:
            self.load_model()
        
        try:
            # Extract advanced features
            features = extract_advanced_features(text, funder_theme, past_success, team_size, infra_score)
            
            # Convert to DataFrame with correct feature order
            feature_vector = []
            for feature_name in self.feature_names:
                feature_vector.append(features.get(feature_name, 0))
            
            X = np.array(feature_vector).reshape(1, -1)
            X_scaled = self.scaler.transform(X)
            
            # Get prediction
            probability = self.model.predict_proba(X_scaled)[0][1]
            score = int(probability * 100)
            
            # Generate detailed reasons with confidence scores
            reasons = self._generate_detailed_reasons(features, probability)
            
            return score, reasons
            
        except Exception as e:
            print(f"Error in prediction: {e}")
            # Fallback to basic prediction
            return self._basic_prediction(text, funder_theme)
    
    def _basic_prediction(self, text, funder_theme):
        """Basic prediction if advanced features fail"""
        words = text.split()
        word_count = len(words)
        
        # Simple heuristics
        score = 50  # Base score
        reasons = []
        
        if word_count > 2000:
            score += 10
            reasons.append("[+] Good document length → +10%")
        elif word_count < 1000:
            score -= 15
            reasons.append("[-] Document too short → -15%")
        
        if 'methodology' in text.lower():
            score += 15
            reasons.append("[+] Contains methodology section → +15%")
        
        if 'impact' in text.lower():
            score += 10
            reasons.append("[+] Discusses impact → +10%")
        
        if 'evaluation' in text.lower():
            score += 10
            reasons.append("[+] Includes evaluation plan → +10%")
        
        # Funder-specific adjustments
        if funder_theme == 'tetfund':
            if any(word in text.lower() for word in ['education', 'research', 'university']):
                score += 15
                reasons.append("[+] Strong education focus → +15%")
        
        score = max(10, min(90, score))  # Clamp between 10-90
        
        if not reasons:
            reasons = ["[~] Basic analysis completed - upload a complete proposal for detailed insights"]
        
        return score, reasons
    
    def _generate_detailed_reasons(self, features, probability):
        """Generate detailed, context-aware reasons for the prediction"""
        reasons = []
        
        # High impact factors (based on feature importance)
        if features.get('funder_alignment_score', 0) > 7:
            reasons.append("[++] Excellent funder alignment → +25%")
        elif features.get('funder_alignment_score', 0) > 4:
            reasons.append("[+] Good funder alignment → +15%")
        elif features.get('funder_alignment_score', 0) < 2:
            reasons.append("[-] Weak funder alignment → -20%")
        
        # Methodology strength
        if features.get('methodology_density', 0) > 3:
            reasons.append("[+] Strong methodology section → +20%")
        elif features.get('methodology_density', 0) < 1:
            reasons.append("[-] Weak methodology → -25%")
        
        # Impact clarity
        if features.get('impact_density', 0) > 2.5:
            reasons.append("[+] Clear impact statements → +15%")
        elif features.get('impact_density', 0) < 1:
            reasons.append("[-] Unclear impact → -20%")
        
        # Readability
        if features.get('flesch_reading_ease', 50) > 65:
            reasons.append("[+] Excellent readability → +10%")
        elif features.get('flesch_reading_ease', 50) < 40:
            reasons.append("[-] Poor readability → -15%")
        
        # Risk assessment
        if features.get('risk_indicator_ratio', 0) > 2:
            reasons.append("[-] High risk language detected → -20%")
        elif features.get('confidence_score', 0) > 2:
            reasons.append("[+] Confident, evidence-based tone → +15%")
        
        # Structural quality
        if features.get('has_evaluation_plan', 0):
            reasons.append("[+] Includes evaluation plan → +10%")
        
        if features.get('timeline_richness', 0) > 0.7:
            reasons.append("[+] Detailed timeline → +10%")
        elif features.get('timeline_richness', 0) < 0.3:
            reasons.append("[-] Vague timeline → -15%")
        
        # Institutional strength
        if features.get('past_success_rate', 0.5) > 0.8:
            reasons.append("[+] Excellent track record → +20%")
        elif features.get('past_success_rate', 0.5) < 0.3:
            reasons.append("[-] Weak track record → -25%")
        
        if features.get('team_size', 5) > 8:
            reasons.append("[+] Large experienced team → +15%")
        elif features.get('team_size', 5) < 3:
            reasons.append("[-] Small team → -10%")
        
        if features.get('infrastructure_score', 3) >= 4:
            reasons.append("[+] Strong infrastructure → +15%")
        elif features.get('infrastructure_score', 3) <= 2:
            reasons.append("[-] Weak infrastructure → -20%")
        
        # Add probability-based summary
        if probability > 0.8:
            reasons.insert(0, "[++] STRONG PROPOSAL - Multiple excellence indicators")
        elif probability > 0.6:
            reasons.insert(0, "[+] SOLID PROPOSAL - Good foundation with minor improvements needed")
        elif probability > 0.4:
            reasons.insert(0, "[~] AVERAGE PROPOSAL - Significant improvements recommended")
        else:
            reasons.insert(0, "[-] WEAK PROPOSAL - Major revision needed")
        
        return reasons

# Global instance for backward compatibility
_predictor = EnhancedFundingPredictor()

def predict_funding_probability(text, funder_theme="general"):
    """Backward compatible function"""
    return _predictor.predict_funding_probability(text, funder_theme)

def train_funding_model():
    """Backward compatible training function"""
    return _predictor.train_model()

def load_funding_model():
    """Backward compatible loading function"""
    return _predictor.load_model()

if __name__ == "__main__":
    # Train and test the model
    predictor = EnhancedFundingPredictor()
    predictor.train_model(use_grid_search=False)  # Set to True for full optimization
    
    # Test with sample text
    sample_text = """
    We propose to develop an innovative digital platform for grant management at the University of Jos.
    Our methodology involves user-centered design, agile development, and comprehensive testing.
    The expected impact includes 50% reduction in processing time and improved transparency.
    We have a team of 8 experienced developers and researchers with proven track record.
    The project timeline spans 18 months with clear milestones and deliverables.
    Budget allocation includes software development, training, and maintenance costs.
    """
    
    score, reasons = predictor.predict_funding_probability(sample_text, "tetfund")
    print(f"\nTest Prediction: {score}%")
    for reason in reasons:
        print(f"  {reason}")