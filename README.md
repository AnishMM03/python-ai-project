# Python AI Integration Project

A comprehensive Python project demonstrating AI/ML integration with a conversational chatbot, sentiment analysis, and text classification capabilities.

## Features

- 🤖 **Conversational AI Chatbot** - Uses transformer-based models for intelligent conversations
- 📊 **Sentiment Analysis** - Analyzes sentiment in text with high accuracy
- 🏷️ **Text Classification** - Classifies text into predefined categories
- 🔌 **API Integration** - RESTful API endpoints for all AI features
- 📈 **Model Training** - Scripts for training custom models
- 🧪 **Unit Tests** - Comprehensive test suite
- 📦 **Docker Support** - Containerized deployment

## Project Structure

```
python-ai-project/
├── README.md
├── requirements.txt
├── setup.py
├── .env.example
├── docker-compose.yml
├── Dockerfile
├── config/
│   ├── __init__.py
│   └── settings.py
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── chatbot.py
│   │   ├── sentiment_analyzer.py
│   │   └── text_classifier.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── preprocessing.py
│   │   └── logger.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── app.py
│   └── training/
│       ├── __init__.py
│       ├── train_sentiment.py
│       └── train_classifier.py
├── data/
├── tests/
│   ├── __init__.py
│   ├── test_chatbot.py
│   ├── test_sentiment.py
│   └── test_classifier.py
└── scripts/
    ├── download_models.py
    └── preprocess_data.py
```

## Installation

### Prerequisites
- Python 3.8+
- pip or conda

### Setup

```bash
git clone https://github.com/AnishMM03/python-ai-project.git
cd python-ai-project
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Start API Server
```bash
python src/api/app.py
```

### Run Tests
```bash
pytest tests/ -v
```

## API Endpoints

- **POST** `/api/chat` - Conversational chatbot
- **POST** `/api/sentiment` - Sentiment analysis
- **POST** `/api/classify` - Text classification

## License

MIT License