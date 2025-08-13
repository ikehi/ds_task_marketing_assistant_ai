#!/usr/bin/env python3
"""
Test script to verify Groq integration
This script tests the Groq API connection and basic functionality
"""

import os
import sys
from dotenv import load_dotenv

# Add backend to path
sys.path.append('backend')

def test_groq_import():
    """Test if Groq can be imported"""
    print("🔍 Testing Groq import...")
    try:
        import groq
        print("✅ Groq import successful")
        return True
    except ImportError as e:
        print(f"❌ Groq import failed: {e}")
        return False

def test_groq_api_key():
    """Test if Groq API key is configured"""
    print("\n🔑 Testing Groq API key...")
    load_dotenv()
    
    groq_api_key = os.getenv("GROQ_API_KEY")
    if not groq_api_key or groq_api_key == "your_groq_api_key_here":
        print("❌ Groq API key not configured")
        print("Please set GROQ_API_KEY in your .env file")
        return False
    
    print("✅ Groq API key found")
    return True

def test_groq_connection():
    """Test Groq API connection"""
    print("\n🌐 Testing Groq API connection...")
    
    try:
        import groq
        from config import Config
        
        client = groq.Groq(api_key=Config.GROQ_API_KEY)
        
        # Simple test request
        response = client.chat.completions.create(
            model=Config.GROQ_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": "Say 'Hello, Groq integration test successful!'"
                }
            ],
            max_tokens=50,
            temperature=0.1
        )
        
        result = response.choices[0].message.content
        print(f"✅ Groq API connection successful")
        print(f"Response: {result}")
        return True
        
    except Exception as e:
        print(f"❌ Groq API connection failed: {e}")
        return False

def test_copywriter_integration():
    """Test if Copywriter can be initialized with Groq"""
    print("\n📝 Testing Copywriter integration...")
    
    try:
        from copywriter import Copywriter
        
        copywriter = Copywriter()
        print("✅ Copywriter initialized successfully with Groq")
        return True
        
    except Exception as e:
        print(f"❌ Copywriter initialization failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Groq Integration Test")
    print("=" * 40)
    
    tests = [
        test_groq_import,
        test_groq_api_key,
        test_groq_connection,
        test_copywriter_integration
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 40)
    print(f"✅ {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Groq integration is working correctly.")
    else:
        print("⚠️  Some tests failed. Please check your configuration.")

if __name__ == "__main__":
    main() 