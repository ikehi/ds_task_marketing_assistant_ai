#!/usr/bin/env python3
"""
Test script for Marketing Assistant AI API
This script demonstrates how to use the API endpoints
"""

import requests
import json
import time

# Configuration
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test the health check endpoint"""
    print("🔍 Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to API. Make sure the server is running.")
        return False

def test_generate_copy():
    """Test the copy generation endpoint"""
    print("\n📝 Testing copy generation...")
    
    test_cases = [
        {
            "prompt": "Write a social media post for our new fitness product launch",
            "content_type": "social",
            "additional_context": {
                "product_name": "SmartFit Pro",
                "target_audience": "fitness enthusiasts"
            }
        },
        {
            "prompt": "Create an email campaign for our premium business solution",
            "content_type": "email",
            "additional_context": {
                "target_audience": "business owners",
                "key_benefit": "increased productivity"
            }
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n--- Test Case {i} ---")
        print(f"Prompt: {test_case['prompt']}")
        print(f"Content Type: {test_case['content_type']}")
        
        try:
            response = requests.post(f"{BASE_URL}/generate-copy", json=test_case)
            if response.status_code == 200:
                result = response.json()
                print("✅ Copy generated successfully!")
                print(f"Generated Copy: {result['copy'][:100]}...")
                print(f"Validation Score: {result['validation']['score']}")
                print(f"Relevant Content Used: {result['relevant_content_used']}")
            else:
                print(f"❌ Copy generation failed: {response.status_code}")
                print(f"Error: {response.text}")
        except Exception as e:
            print(f"❌ Error: {str(e)}")

def test_search():
    """Test the search endpoint"""
    print("\n🔍 Testing search functionality...")
    
    search_queries = [
        "product launch",
        "fitness campaign",
        "business solution"
    ]
    
    for query in search_queries:
        print(f"\nSearching for: '{query}'")
        try:
            response = requests.post(f"{BASE_URL}/search", json={
                "query": query,
                "top_k": 3
            })
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Found {result['total_found']} results")
                for i, doc in enumerate(result['results'][:2], 1):
                    print(f"  {i}. {doc['text'][:80]}...")
            else:
                print(f"❌ Search failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Error: {str(e)}")

def test_brand_guidelines():
    """Test brand guidelines endpoints"""
    print("\n🎨 Testing brand guidelines...")
    
    try:
        # Get current guidelines
        response = requests.get(f"{BASE_URL}/brand-guidelines")
        if response.status_code == 200:
            guidelines = response.json()
            print("✅ Current brand guidelines:")
            print(f"  Brand Voice: {guidelines['brand_voice']}")
            print(f"  Brand Tone: {guidelines['brand_tone']}")
            print(f"  Keywords Count: {guidelines['keywords_count']}")
            print(f"  Phrases Count: {guidelines['phrases_count']}")
        else:
            print(f"❌ Failed to get guidelines: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def test_system_stats():
    """Test system statistics endpoint"""
    print("\n📊 Testing system statistics...")
    
    try:
        response = requests.get(f"{BASE_URL}/system-stats")
        if response.status_code == 200:
            stats = response.json()
            print("✅ System statistics:")
            print(f"  Total Documents: {stats['vector_store']['total_documents']}")
            print(f"  Total Generations: {stats['total_generations']}")
            print(f"  Embedding Dimension: {stats['vector_store']['embedding_dimension']}")
        else:
            print(f"❌ Failed to get stats: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def main():
    """Run all tests"""
    print("🚀 Marketing Assistant AI - API Test Suite")
    print("=" * 50)
    
    # Test health check first
    if not test_health_check():
        print("\n❌ API is not available. Please start the server first:")
        print("cd backend && python main.py")
        return
    
    # Run all tests
    test_generate_copy()
    test_search()
    test_brand_guidelines()
    test_system_stats()
    
    print("\n" + "=" * 50)
    print("✅ All tests completed!")

if __name__ == "__main__":
    main() 