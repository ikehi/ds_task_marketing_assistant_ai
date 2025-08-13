import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Configuration
    API_TITLE = "Marketing Assistant AI"
    API_VERSION = "1.0.0"
    API_DESCRIPTION = "AI-powered marketing copy generation tool"
    
    # Cohere Configuration (for embeddings only) - Optional
    COHERE_API_KEY = os.getenv("COHERE_API_KEY", "")
    COHERE_MODEL = "embed-english-v3.0"
    
    # Groq Configuration (for LLM) - Required
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL = "llama3-8b-8192"  # Fast and reliable model
    
    # Vector Database Configuration
    VECTOR_DIMENSION = 1024  # embed-english-v3.0 produces 1024-dimensional embeddings
    FAISS_INDEX_PATH = "data/vector_index"
    
    # File Paths
    DATA_DIR = "data"
    PAST_CAMPAIGNS_DIR = "data/past_campaigns"
    USER_QUERIES_DIR = "data/user_queries"
    STYLE_GUIDELINES_DIR = "data/style_guidelines"
    
    # AI Model Configuration
    MAX_TOKENS = 1000
    TEMPERATURE = 0.7
    
    # Brand Style Configuration
    BRAND_TONE = "professional, friendly, and authoritative"
    BRAND_VOICE = "Adriana James"
    
    @classmethod
    def get_use_embeddings(cls):
        """Dynamically check if embeddings should be used"""
        return bool(cls.COHERE_API_KEY and cls.COHERE_API_KEY != "your_cohere_api_key_here")
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        if not cls.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY environment variable is required for text generation")
        
        if not cls.get_use_embeddings():
            print("⚠️  Cohere API key not configured - embeddings disabled")
            print("   The system will work with basic text generation only")
            print("   For full functionality, add a valid COHERE_API_KEY to your .env file")
        else:
            print("✅ Cohere API key configured - embeddings enabled")
        
        # Create directories if they don't exist
        os.makedirs(cls.DATA_DIR, exist_ok=True)
        os.makedirs(cls.PAST_CAMPAIGNS_DIR, exist_ok=True)
        os.makedirs(cls.USER_QUERIES_DIR, exist_ok=True)
        os.makedirs(cls.STYLE_GUIDELINES_DIR, exist_ok=True) 