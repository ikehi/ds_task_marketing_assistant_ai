import json
import os
from typing import Dict, List, Any
from config import Config

class BrandStyleManager:
    def __init__(self):
        self.style_guidelines_path = Config.STYLE_GUIDELINES_DIR
        self.brand_tone = Config.BRAND_TONE
        self.brand_voice = Config.BRAND_VOICE
        self.style_guidelines = self.load_style_guidelines()
    
    def load_style_guidelines(self) -> Dict[str, Any]:
        """Load brand style guidelines from files"""
        guidelines = {
            'tone': self.brand_tone,
            'voice': self.brand_voice,
            'do_use': [],
            'dont_use': [],
            'examples': [],
            'keywords': [],
            'phrases': []
        }
        
        # Load from style guidelines directory
        if os.path.exists(self.style_guidelines_path):
            for filename in os.listdir(self.style_guidelines_path):
                if filename.endswith('.json'):
                    file_path = os.path.join(self.style_guidelines_path, filename)
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            file_guidelines = json.load(f)
                            guidelines.update(file_guidelines)
                    except Exception as e:
                        print(f"Error loading style guideline {filename}: {e}")
        
        return guidelines
    
    def get_brand_prompt(self) -> str:
        """Generate a brand-specific prompt for AI generation"""
        prompt = f"""
        You are {self.brand_voice}, a marketing expert. Write content that reflects the following brand style:
        
        Brand Tone: {self.brand_tone}
        
        Guidelines:
        - Use professional yet friendly language
        - Be authoritative and confident
        - Focus on value and benefits
        - Use clear, concise messaging
        - Maintain consistency with brand voice
        
        Do use: {', '.join(self.style_guidelines.get('do_use', []))}
        Don't use: {', '.join(self.style_guidelines.get('dont_use', []))}
        
        Keywords to incorporate: {', '.join(self.style_guidelines.get('keywords', []))}
        Preferred phrases: {', '.join(self.style_guidelines.get('phrases', []))}
        
        Example style: {self.style_guidelines.get('examples', ['Professional, friendly, and authoritative'])}
        """
        return prompt.strip()
    
    def validate_content(self, content: str) -> Dict[str, Any]:
        """
        Validate if content aligns with brand guidelines
        
        Args:
            content: Content to validate
            
        Returns:
            Dictionary with validation results
        """
        validation = {
            'is_aligned': True,
            'issues': [],
            'suggestions': [],
            'score': 1.0
        }
        
        content_lower = content.lower()
        
        # Check for forbidden words/phrases
        dont_use = self.style_guidelines.get('dont_use', [])
        for phrase in dont_use:
            if phrase.lower() in content_lower:
                validation['issues'].append(f"Avoid using: '{phrase}'")
                validation['is_aligned'] = False
                validation['score'] -= 0.1
        
        # Check for preferred keywords
        keywords = self.style_guidelines.get('keywords', [])
        keyword_count = 0
        for keyword in keywords:
            if keyword.lower() in content_lower:
                keyword_count += 1
        
        if keywords and keyword_count == 0:
            validation['suggestions'].append("Consider incorporating brand keywords")
            validation['score'] -= 0.05
        
        # Check tone indicators
        tone_indicators = ['professional', 'friendly', 'authoritative']
        tone_score = 0
        for indicator in tone_indicators:
            if indicator in content_lower:
                tone_score += 1
        
        if tone_score < 1:
            validation['suggestions'].append("Content may not reflect the desired brand tone")
            validation['score'] -= 0.1
        
        validation['score'] = max(0.0, validation['score'])
        
        return validation
    
    def enhance_content(self, content: str) -> str:
        """
        Enhance content to better align with brand guidelines
        
        Args:
            content: Original content
            
        Returns:
            Enhanced content
        """
        enhanced = content
        
        # Add brand keywords if missing
        keywords = self.style_guidelines.get('keywords', [])
        content_lower = content.lower()
        
        for keyword in keywords:
            if keyword.lower() not in content_lower:
                # Try to naturally incorporate the keyword
                # This is a simple implementation - could be enhanced with more sophisticated NLP
                pass
        
        # Add preferred phrases if appropriate
        phrases = self.style_guidelines.get('phrases', [])
        for phrase in phrases:
            if phrase.lower() not in content_lower:
                # Could add logic to incorporate phrases naturally
                pass
        
        return enhanced
    
    def save_style_guideline(self, guideline_type: str, data: Any):
        """
        Save a new style guideline
        
        Args:
            guideline_type: Type of guideline (e.g., 'keywords', 'phrases')
            data: Guideline data
        """
        self.style_guidelines[guideline_type] = data
        
        # Save to file
        file_path = os.path.join(self.style_guidelines_path, f"{guideline_type}.json")
        os.makedirs(self.style_guidelines_path, exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump({guideline_type: data}, f, indent=2)
    
    def get_style_summary(self) -> Dict[str, Any]:
        """Get a summary of current brand style guidelines"""
        return {
            'brand_voice': self.brand_voice,
            'brand_tone': self.brand_tone,
            'guidelines_count': len(self.style_guidelines),
            'keywords_count': len(self.style_guidelines.get('keywords', [])),
            'phrases_count': len(self.style_guidelines.get('phrases', [])),
            'examples_count': len(self.style_guidelines.get('examples', []))
        } 