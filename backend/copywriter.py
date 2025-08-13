import cohere
import groq
import json
import uuid
from typing import Dict, List, Any, Optional
from datetime import datetime
from config import Config
from vector_store import VectorStore
from brand_style import BrandStyleManager
from embeddings import EmbeddingManager

class Copywriter:
    def __init__(self):
        self.groq_client = groq.Groq(api_key=Config.GROQ_API_KEY)  # Add Groq client
        
        # Initialize Cohere only if available
        if Config.get_use_embeddings():
            self.co = cohere.Client(Config.COHERE_API_KEY)  # Keep for embeddings
            self.vector_store = VectorStore()
            self.embedding_manager = EmbeddingManager()
        else:
            self.co = None
            self.vector_store = None
            self.embedding_manager = None
            
        self.brand_style = BrandStyleManager()
    
    def generate_copy(self, prompt: str, content_type: str = "general", 
                      additional_context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Generate marketing copy based on the prompt and content type
        
        Args:
            prompt: User's request for copy generation
            content_type: Type of content (email, social, website, etc.)
            additional_context: Additional context for generation
            
        Returns:
            Dictionary containing generated copy and metadata
        """
        try:
            print(f"🔍 Generating copy for: {content_type}")
            
            # Step 1: Preprocessing - Extract key details and find relevant past content
            relevant_content = self._find_relevant_content(prompt, content_type)
            print(f"📚 Found {len(relevant_content)} relevant content items")
            
            # Step 2: Build comprehensive prompt with brand guidelines
            enhanced_prompt = self._build_enhanced_prompt(prompt, content_type, relevant_content, additional_context)
            print(f"📝 Built enhanced prompt ({len(enhanced_prompt)} characters)")
            
            # Step 3: Generate copy using Groq
            generated_copy = self._generate_with_groq(enhanced_prompt, content_type)
            print(f"✨ Generated copy ({len(generated_copy)} characters)")
            
            # Step 4: Validate and enhance content
            validation = self.brand_style.validate_content(generated_copy)
            if not validation['is_aligned']:
                generated_copy = self.brand_style.enhance_content(generated_copy)
                validation = self.brand_style.validate_content(generated_copy)
            
            # Step 5: Store the query and result for future learning
            self._store_generation_data(prompt, generated_copy, content_type, validation)
            
            return {
                'copy': generated_copy,
                'content_type': content_type,
                'validation': validation,
                'relevant_content_used': len(relevant_content),
                'generation_id': str(uuid.uuid4()),
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"❌ Error in generate_copy: {str(e)}")
            return {
                'error': str(e),
                'copy': None,
                'content_type': content_type,
                'generation_id': str(uuid.uuid4()),
                'timestamp': datetime.now().isoformat()
            }
    
    def _find_relevant_content(self, prompt: str, content_type: str) -> List[Dict[str, Any]]:
        """Find relevant past content from vector store"""
        # If embeddings are disabled, return empty list
        if not Config.get_use_embeddings() or not self.vector_store:
            return []
            
        # Search for similar content
        search_query = f"{content_type} {prompt}"
        relevant_docs = self.vector_store.search(search_query, top_k=3)
        
        # Filter by content type if available
        filtered_docs = []
        for doc in relevant_docs:
            if doc.get('metadata', {}).get('content_type') == content_type:
                filtered_docs.append(doc)
        
        return filtered_docs if filtered_docs else relevant_docs
    
    def _build_enhanced_prompt(self, prompt: str, content_type: str, 
                              relevant_content: List[Dict[str, Any]], 
                              additional_context: Optional[Dict[str, Any]]) -> str:
        """Build an enhanced prompt with brand guidelines and relevant content"""
        
        # Start with brand guidelines
        enhanced_prompt = self.brand_style.get_brand_prompt()
        
        # Add content type specific instructions
        content_type_instructions = self._get_content_type_instructions(content_type)
        enhanced_prompt += f"\n\nContent Type: {content_type}\n{content_type_instructions}"
        
        # Add relevant past content as examples (only if embeddings are enabled)
        if Config.get_use_embeddings() and relevant_content:
            enhanced_prompt += "\n\nRelevant past content for reference:\n"
            for i, doc in enumerate(relevant_content[:2]):  # Limit to 2 examples
                enhanced_prompt += f"Example {i+1}: {doc['text'][:200]}...\n"
        
        # Add additional context
        if additional_context:
            enhanced_prompt += f"\n\nAdditional Context:\n"
            for key, value in additional_context.items():
                enhanced_prompt += f"{key}: {value}\n"
        
        # Add the main prompt
        enhanced_prompt += f"\n\nUser Request: {prompt}\n\nGenerate the requested copy:"
        
        return enhanced_prompt
    
    def _get_content_type_instructions(self, content_type: str) -> str:
        """Get specific instructions for different content types"""
        instructions = {
            "email": "Write a compelling email that drives action. Include a clear subject line and call-to-action.",
            "social": "Create engaging social media content that encourages interaction and sharing.",
            "website": "Write clear, SEO-friendly website copy that converts visitors.",
            "campaign": "Develop a comprehensive marketing campaign with multiple touchpoints.",
            "funnel": "Create persuasive funnel copy that guides prospects through the sales process.",
            "ad": "Write attention-grabbing ad copy that drives clicks and conversions."
        }
        
        return instructions.get(content_type, "Write professional marketing copy that aligns with the brand voice.")
    
    def _generate_with_groq(self, prompt: str, content_type: str) -> str:
        """Generate copy using Groq's chat completion API"""
        try:
            response = self.groq_client.chat.completions.create(
                model=Config.GROQ_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional marketing copywriter. Generate high-quality, engaging marketing copy that aligns with the provided brand guidelines and content type requirements."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=Config.MAX_TOKENS,
                temperature=Config.TEMPERATURE,
                top_p=1,
                stream=False
            )
            
            generated_text = response.choices[0].message.content.strip()
            
            # Clean up the generated text
            if generated_text.startswith("Generated copy:"):
                generated_text = generated_text[len("Generated copy:"):].strip()
            
            return generated_text
            
        except Exception as e:
            raise Exception(f"Error generating copy with Groq: {str(e)}")
    
    def _store_generation_data(self, prompt: str, generated_copy: str, 
                              content_type: str, validation: Dict[str, Any]):
        """Store generation data for future learning"""
        generation_data = {
            'id': str(uuid.uuid4()),
            'prompt': prompt,
            'generated_copy': generated_copy,
            'content_type': content_type,
            'validation_score': validation.get('score', 0.0),
            'timestamp': datetime.now().isoformat(),
            'metadata': {
                'content_type': content_type,
                'validation_issues': validation.get('issues', []),
                'validation_suggestions': validation.get('suggestions', [])
            }
        }
        
        # Store in vector store for future reference (only if embeddings are enabled)
        if Config.get_use_embeddings() and self.vector_store:
            self.vector_store.add_documents([{
                'text': f"Prompt: {prompt}\nGenerated Copy: {generated_copy}",
                'metadata': generation_data['metadata']
            }])
        
        # Save to user queries directory
        self._save_to_file(generation_data, 'user_queries')
    
    def _save_to_file(self, data: Dict[str, Any], directory: str):
        """Save data to a JSON file in the specified directory"""
        import os
        
        file_path = os.path.join(Config.DATA_DIR, directory, f"{data['id']}.json")
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
    
    def add_training_data(self, documents: List[Dict[str, Any]]):
        """Add training data to the vector store"""
        if Config.get_use_embeddings() and self.vector_store:
            self.vector_store.add_documents(documents)
        else:
            print("⚠️  Training data not stored - embeddings disabled")
    
    def get_generation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent generation history"""
        if not Config.get_use_embeddings() or not self.vector_store:
            return []
            
        all_docs = self.vector_store.get_all_documents()
        # Filter for generation data and sort by timestamp
        generation_docs = [doc for doc in all_docs if 'Generated Copy:' in doc.get('text', '')]
        return generation_docs[-limit:] if generation_docs else []
    
    def update_brand_guidelines(self, guideline_type: str, data: Any):
        """Update brand style guidelines"""
        self.brand_style.save_style_guideline(guideline_type, data)
    
    def get_system_stats(self) -> Dict[str, Any]:
        """Get system statistics"""
        if Config.get_use_embeddings() and self.vector_store:
            vector_stats = self.vector_store.get_index_stats()
        else:
            vector_stats = {"total_documents": 0, "index_size": 0}
            
        brand_stats = self.brand_style.get_style_summary()
        
        return {
            'vector_store': vector_stats,
            'brand_style': brand_stats,
            'total_generations': len(self.get_generation_history(1000)),
            'embeddings_enabled': Config.get_use_embeddings()
        } 