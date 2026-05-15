import pytest
from src.models.chatbot import Chatbot

@pytest.fixture
def bot():
    return Chatbot()

def test_chatbot_initialization(bot):
    assert bot.model is not None
    assert bot.tokenizer is not None

def test_chat_response(bot):
    response = bot.chat("Hello")
    assert 'response' in response
    assert 'confidence' in response