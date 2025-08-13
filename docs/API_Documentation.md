# Marketing Assistant AI - API Documentation

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, the API does not require authentication. However, you need a valid Cohere API key configured in your environment.

## Endpoints

### 1. Generate Marketing Copy

**Endpoint:** `POST /generate-copy`

Generate marketing copy based on a prompt and content type.

**Request Body:**
```json
{
  "prompt": "Write a social media post for our new product launch",
  "content_type": "social",
  "additional_context": {
    "target_audience": "young professionals",
    "product_name": "SmartFit Pro",
    "key_benefits": ["fitness tracking", "health monitoring"]
  }
}
```

**Response:**
```json
{
  "copy": "Transform your fitness journey with our revolutionary SmartFit Pro. Experience the difference that cutting-edge technology makes in your daily health monitoring. Don't miss out on exclusive early access to this premium fitness tracking solution. Join thousands of satisfied customers who have already discovered the secret to their best fitness experience yet.",
  "content_type": "social",
  "validation": {
    "is_aligned": true,
    "issues": [],
    "suggestions": [],
    "score": 0.95
  },
  "relevant_content_used": 2,
  "generation_id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

**Content Types:**
- `email`: Email campaigns
- `social`: Social media posts
- `website`: Website copy
- `campaign`: Marketing campaigns
- `funnel`: Sales funnel copy
- `ad`: Advertisement copy
- `general`: General marketing copy

### 2. Health Check

**Endpoint:** `GET /health`

Check the health status of the system.

**Response:**
```json
{
  "status": "healthy",
  "system_stats": {
    "vector_store": {
      "total_documents": 150,
      "index_size": 150,
      "embedding_dimension": 4096
    },
    "brand_style": {
      "brand_voice": "Adriana James",
      "brand_tone": "professional, friendly, and authoritative",
      "guidelines_count": 5,
      "keywords_count": 15,
      "phrases_count": 8,
      "examples_count": 3
    },
    "total_generations": 45
  }
}
```

### 3. Add Training Data

**Endpoint:** `POST /add-training-data`

Add new training data to the vector store.

**Request Body:**
```json
{
  "documents": [
    {
      "text": "Transform your business with our innovative solutions. Experience the difference that quality service makes.",
      "metadata": {
        "content_type": "email",
        "campaign_type": "business_solutions",
        "target_audience": "business_owners"
      }
    }
  ]
}
```

**Response:**
```json
{
  "message": "Successfully added 1 documents"
}
```

### 4. Search Content

**Endpoint:** `POST /search`

Search for relevant content in the vector store.

**Request Body:**
```json
{
  "query": "product launch campaign",
  "top_k": 5
}
```

**Response:**
```json
{
  "query": "product launch campaign",
  "results": [
    {
      "text": "Transform your summer with our revolutionary new product line...",
      "metadata": {
        "content_type": "campaign",
        "campaign_type": "product_launch"
      },
      "relevance_score": 0.92
    }
  ],
  "total_found": 1
}
```

### 5. Update Brand Guidelines

**Endpoint:** `POST /update-brand-guidelines`

Update brand style guidelines.

**Request Body:**
```json
{
  "guideline_type": "keywords",
  "data": ["innovative", "premium", "exclusive", "transformative"]
}
```

**Response:**
```json
{
  "message": "Successfully updated keywords guidelines"
}
```

**Guideline Types:**
- `keywords`: Brand keywords
- `phrases`: Preferred phrases
- `do_use`: Words/phrases to use
- `dont_use`: Words/phrases to avoid
- `examples`: Example content

### 6. Get Brand Guidelines

**Endpoint:** `GET /brand-guidelines`

Get current brand style guidelines summary.

**Response:**
```json
{
  "brand_voice": "Adriana James",
  "brand_tone": "professional, friendly, and authoritative",
  "guidelines_count": 5,
  "keywords_count": 15,
  "phrases_count": 8,
  "examples_count": 3
}
```

### 7. Get Generation History

**Endpoint:** `GET /generation-history?limit=10`

Get recent copy generation history.

**Response:**
```json
{
  "history": [
    {
      "text": "Prompt: Write a social media post for our new product launch\nGenerated Copy: Transform your fitness journey...",
      "metadata": {
        "content_type": "social",
        "validation_issues": [],
        "validation_suggestions": []
      },
      "relevance_score": 0.95
    }
  ],
  "total_returned": 10
}
```

### 8. Get System Statistics

**Endpoint:** `GET /system-stats`

Get comprehensive system statistics.

**Response:**
```json
{
  "vector_store": {
    "total_documents": 150,
    "index_size": 150,
    "embedding_dimension": 4096
  },
  "brand_style": {
    "brand_voice": "Adriana James",
    "brand_tone": "professional, friendly, and authoritative",
    "guidelines_count": 5,
    "keywords_count": 15,
    "phrases_count": 8,
    "examples_count": 3
  },
  "total_generations": 45
}
```

### 9. Get All Documents

**Endpoint:** `GET /documents`

Get all documents in the vector store.

**Response:**
```json
{
  "documents": [
    {
      "text": "Transform your summer with our revolutionary new product line...",
      "metadata": {
        "content_type": "campaign",
        "campaign_type": "product_launch"
      }
    }
  ],
  "total_documents": 150
}
```

### 10. Delete Document

**Endpoint:** `DELETE /documents/{document_id}`

Delete a specific document from the vector store.

**Response:**
```json
{
  "message": "Successfully deleted document campaign_001"
}
```

## Error Responses

All endpoints return standard HTTP status codes:

- `200`: Success
- `400`: Bad Request
- `404`: Not Found
- `500`: Internal Server Error

**Error Response Format:**
```json
{
  "detail": "Error message describing what went wrong"
}
```

## Rate Limiting

Currently, there are no rate limits implemented. However, be mindful of Cohere API rate limits.

## Examples

### Python Client Example

```python
import requests
import json

# Base URL
base_url = "http://localhost:8000"

# Generate copy
def generate_copy(prompt, content_type="general"):
    url = f"{base_url}/generate-copy"
    data = {
        "prompt": prompt,
        "content_type": content_type
    }
    response = requests.post(url, json=data)
    return response.json()

# Add training data
def add_training_data(documents):
    url = f"{base_url}/add-training-data"
    data = {"documents": documents}
    response = requests.post(url, json=data)
    return response.json()

# Search content
def search_content(query, top_k=5):
    url = f"{base_url}/search"
    data = {"query": query, "top_k": top_k}
    response = requests.post(url, json=data)
    return response.json()

# Example usage
if __name__ == "__main__":
    # Generate email copy
    result = generate_copy(
        "Write an email campaign for our new fitness product",
        "email"
    )
    print(json.dumps(result, indent=2))
```

### cURL Examples

```bash
# Generate copy
curl -X POST "http://localhost:8000/generate-copy" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Write a social media post for our new product",
    "content_type": "social"
  }'

# Health check
curl -X GET "http://localhost:8000/health"

# Search content
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "product launch",
    "top_k": 5
  }'
```

## WebSocket Support

Currently, the API only supports HTTP requests. WebSocket support for real-time copy generation may be added in future versions.

## Versioning

The API version is included in the response headers and can be accessed via the root endpoint.

## Support

For API support or questions, please refer to the main documentation or contact the development team. 