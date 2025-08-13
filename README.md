# Marketing Assistant AI

## Project Overview

Marketing Assistant AI is an AI-powered tool designed to streamline the process of ideation, copywriting, and marketing campaign creation. It generates marketing content in line with the brand tone and voice of Adriana James, producing drafts that can be validated and refined by a human marketer.

## Objectives

* Reduce the time required to generate marketing copy.
* Create content for emails, campaigns, social media, website copy, funnel pages, and more.
* Ensure the AI produces copywriting that aligns with the brand tone and voice of Adriana James.
* Allow ongoing updates to improve the AI’s performance and accuracy.

## Deliverables

* A custom-trained LLM fine-tuned for marketing and copywriting.
* Ability to generate copy in the same style and brand tone of Adriana James.

## Tech Stack

* **LLM** : Groq for fast and reliable text generation.
* **Embeddings & Re-Ranking** : Cohere for embeddings and ranking results.
* **Backend** : FastAPI for API services.
* **Vector Database** : FAISS for content retrieval.
* **Storage** : Local storage for historical marketing data.

## File Structure

```
Marketing_Assistant_AI/
│-- backend/
│   │-- main.py  # FastAPI backend
│   │-- copywriter.py  # AI-powered copy generation module
│   │-- vector_store.py  # Manages vector database operations
│   │-- embeddings.py  # Generates embeddings using Cohere
│   │-- brand_style.py  # Ensures brand tone consistency
│   │-- config.py  # Configuration settings
│   │-- requirements.txt  # Dependencies
│
│-- data/
│   │-- past_campaigns/  # Stores past marketing campaigns
│   │-- user_queries/  # Stores past user queries for AI training
│   │-- style_guidelines/  # Reference materials for brand tone
│
│-- docs/
│   │-- README.md  # Documentation for new developers
│   │-- API_Documentation.md  # API details
│
│-- .env  # Environment variables
│-- .gitignore  # Git ignore file
│-- LICENSE  # License information
```

## Setup & Installation

### Prerequisites

- Python 3.8 or higher
- Cohere API key (get one at [cohere.ai](https://cohere.ai))
- Groq API key (get one at [groq.com](https://groq.com))
- Git

### Quick Start

1. **Clone the Repository**
```bash
git clone http://23.29.118.76:3000/Test/ds_task_marketing_assistant_ai
cd ds_task_marketing_assistant_ai
```

2. **Run the Setup Script**
```bash
python setup.py
```

3. **Configure Your API Keys**
Edit the `.env` file and replace `your_cohere_api_key_here` with your actual Cohere API key, and `your_groq_api_key_here` with your actual Groq API key.

4. **Start the Server**
```bash
cd backend
cd backend
```

5. **Test the API**
```bash
python test_api.py
```

### Manual Setup

If you prefer to set up manually:

1. **Install Dependencies**
```bash
cd backend
pip install -r requirements.txt
```

2. **Create Environment File**
```bash
cp env_template.txt .env
# Edit .env and add your Cohere API key
```

3. **Start the Server**
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## AI Copywriting Process

1. **User Input** : The user submits a request (e.g., "Generate an email campaign for a product launch").
2. **Preprocessing** : The AI extracts key details and matches them with past marketing data.
3. **Generation** : The fine-tuned LLM creates a draft aligned with Adriana James' brand tone.
4. **Refinement** : The AI applies re-ranking to prioritize relevant content.
5. **Final Output** : The generated copy is displayed for user review and editing.

### Example API Usage

#### Generate Marketing Copy

```python
import requests

url = "http://localhost:8000/generate-copy"
data = {
    "prompt": "Write a social media post for our new product launch",
    "content_type": "social",
    "additional_context": {
        "product_name": "SmartFit Pro",
        "target_audience": "fitness enthusiasts"
    }
}
response = requests.post(url, json=data)
print(response.json())
```

#### Add Training Data

```python
import requests

url = "http://localhost:8000/add-training-data"
data = {
    "documents": [
        {
            "text": "Transform your business with our innovative solutions.",
            "metadata": {
                "content_type": "email",
                "campaign_type": "business_solutions"
            }
        }
    ]
}
response = requests.post(url, json=data)
print(response.json())
```

#### Search for Relevant Content

```python
import requests

url = "http://localhost:8000/search"
data = {"query": "product launch campaign", "top_k": 5}
response = requests.post(url, json=data)
print(response.json())
```

## API Endpoints

### Core Endpoints
- `POST /generate-copy` - Generate marketing copy
- `POST /add-training-data` - Add new training data
- `POST /search` - Search for relevant content
- `GET /health` - Health check

### Management Endpoints
- `GET /system-stats` - Get system statistics
- `GET /generation-history` - Get recent generations
- `POST /update-brand-guidelines` - Update brand guidelines
- `GET /brand-guidelines` - Get current guidelines

For detailed API documentation, see `docs/API_Documentation.md`.

## Success Criteria

* AI generates copywriting that accurately reflects the brand tone.
* AI can be updated with new marketing materials.
* CRUD functionality to manage training data.
* AI adapts to new marketing trends and user queries.

## Testing

Run the test script to verify everything is working:

```bash
python test_api.py
```

## Documentation

- `docs/README.md` - Developer documentation
- `docs/API_Documentation.md` - Complete API reference
- `test_api.py` - Example usage and testing
