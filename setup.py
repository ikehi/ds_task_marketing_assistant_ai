#!/usr/bin/env python3
"""
Setup script for Marketing Assistant AI
This script helps users set up the project and configure their environment
"""

import os
import sys
import subprocess
import shutil

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "backend/requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_environment():
    """Set up environment variables"""
    print("\n🔧 Setting up environment...")
    
    env_file = ".env"
    env_template = "env_template.txt"
    
    if os.path.exists(env_file):
        print("✅ .env file already exists")
        return True
    
    if not os.path.exists(env_template):
        print("❌ env_template.txt not found")
        return False
    
    # Copy template to .env
    shutil.copy(env_template, env_file)
    print("✅ Created .env file from template")
    print("⚠️  Please edit .env file and add your Cohere and Groq API keys")
    return True

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = [
        "data",
        "data/past_campaigns",
        "data/user_queries",
        "data/style_guidelines"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created directory: {directory}")

def check_api_keys():
    """Check if API keys are configured"""
    print("\n🔑 Checking API keys...")
    
    env_file = ".env"
    if not os.path.exists(env_file):
        print("❌ .env file not found")
        return False
    
    with open(env_file, 'r') as f:
        content = f.read()
        
        # Check Cohere API key
        if "your_cohere_api_key_here" in content:
            print("⚠️  Cohere API key not configured")
            print("Please edit .env file and replace 'your_cohere_api_key_here' with your actual Cohere API key")
            return False
        elif "COHERE_API_KEY=" in content:
            print("✅ Cohere API key appears to be configured")
        else:
            print("❌ COHERE_API_KEY not found in .env file")
            return False
        
        # Check Groq API key
        if "your_groq_api_key_here" in content:
            print("⚠️  Groq API key not configured")
            print("Please edit .env file and replace 'your_groq_api_key_here' with your actual Groq API key")
            return False
        elif "GROQ_API_KEY=" in content:
            print("✅ Groq API key appears to be configured")
        else:
            print("❌ GROQ_API_KEY not found in .env file")
            return False
    
    return True

def test_installation():
    """Test the installation"""
    print("\n🧪 Testing installation...")
    
    try:
        # Test importing main modules
        sys.path.append('backend')
        import config
        import copywriter
        import vector_store
        import brand_style
        import embeddings
        print("✅ All modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Marketing Assistant AI - Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed during dependency installation")
        return
    
    # Set up environment
    if not setup_environment():
        print("❌ Setup failed during environment setup")
        return
    
    # Test installation
    if not test_installation():
        print("❌ Setup failed during installation test")
        return
    
    print("\n" + "=" * 40)
    print("✅ Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit .env file and add your Cohere and Groq API keys")
    print("2. Start the server: cd backend && python main.py")
    print("3. Test the API: python test_api.py")
    print("\n📚 For more information, see docs/README.md")

if __name__ == "__main__":
    main() 