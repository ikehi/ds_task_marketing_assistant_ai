# Marketing Assistant AI - Developer Documentation

## Overview

The Marketing Assistant AI is a sophisticated AI-powered tool designed to generate marketing copy that aligns with Adriana James' brand voice and tone. The system uses Groq for fast text generation, Cohere for embeddings and reranking, FAISS for vector storage, and FastAPI for the backend API.

## Architecture

### Core Components

1. **Copywriter** (`copywriter.py`): Main orchestrator that handles the copy generation process using Groq
2. **VectorStore** (`vector_store.py`): Manages FAISS vector database operations
3. **EmbeddingManager** (`embeddings.py`): Handles Cohere API integration for embeddings
4. **BrandStyleManager** (`brand_style.py`): Ensures brand consistency and tone alignment
5. **FastAPI Backend** (`main.py`): RESTful API endpoints

### Data Flow

1. User submits a copy generation request
2. System searches for relevant past content using vector similarity
3. Brand guidelines are applied to create an enhanced prompt
4. Groq's AI generates the initial copy
5. Content is validated against brand guidelines
6. Results are stored for future learning
7. Generated copy is returned to the user

## Setup Instructions

### Prerequisites

- Python 3.8+
- Cohere API key (for embeddings)
- Groq API key (for text generation)
- Git

### Installation

1. Clone the repository:
```bash
git clone http://23.29.118.76:3000/Test/ds_task_marketing_assistant_ai
cd marketing-assistant-ai
```

2. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
# Create .env file
echo "COHERE_API_KEY=your_cohere_api_key_here
GROQ_API_KEY=your_groq_api_key_here" > .env
```

4. Run the application:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Core Endpoints

- `POST /generate-copy`: Generate marketing copy
- `POST /add-training-data`: Add new training data
- `POST /search`: Search for relevant content
- `GET /health`: Health check

### Management Endpoints

- `GET /system-stats`: Get system statistics
- `GET /generation-history`: Get recent generations
- `POST /update-brand-guidelines`: Update brand guidelines
- `GET /brand-guidelines`: Get current guidelines

## Configuration

### Environment Variables

- `COHERE_API_KEY`: Your Cohere API key (required for embeddings)
- `GROQ_API_KEY`: Your Groq API key (required for text generation)
- `COHERE_MODEL`: Embedding model (default: embed-english-v3.0)
- `GROQ_MODEL`: Text generation model (default: llama3-8b-8192)
- `VECTOR_DIMENSION`: Embedding dimension (default: 4096)

### Brand Configuration

Brand guidelines are stored in `data/style_guidelines/` as JSON files:
- `keywords.json`: Brand keywords to incorporate
- `phrases.json`: Preferred phrases and templates
- `do_use.json`: Words/phrases to use
- `dont_use.json`: Words/phrases to avoid

## Development Guidelines

### Code Style

- Follow PEP 8 for Python code
- Use type hints for all function parameters and return values
- Add docstrings for all classes and methods
- Use meaningful variable and function names

### Testing

Run tests before committing:
```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run tests
pytest
```

### Error Handling

- Use try-catch blocks for external API calls
- Return meaningful error messages
- Log errors appropriately
- Validate input data using Pydantic models

### Performance Considerations

- Cache frequently accessed data
- Use async/await for I/O operations
- Optimize vector search queries
- Monitor API rate limits

## Data Management

### Adding Training Data

```python
import requests

data = {
    "documents": [
        {
            "text": "Your marketing content here",
            "metadata": {
                "content_type": "email",
                "campaign_type": "product_launch"
            }
        }
    ]
}

response = requests.post("http://localhost:8000/add-training-data", json=data)
```

### Updating Brand Guidelines

```python
import requests

data = {
    "guideline_type": "keywords",
    "data": ["new", "brand", "keywords"]
}

response = requests.post("http://localhost:8000/update-brand-guidelines", json=data)
```

## Troubleshooting

### Common Issues

1. **Cohere API Key Error**: Ensure your API key is set in the `.env` file
2. **Vector Store Issues**: Check if the data directory exists and has proper permissions
3. **Memory Issues**: Monitor FAISS index size and consider rebuilding if needed

### Logs

Check the console output for detailed error messages and system status.

### Performance Monitoring

Use the `/health` and `/system-stats` endpoints to monitor system performance.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## Support

For technical support or questions, please refer to the main README.md file or contact the development team. 