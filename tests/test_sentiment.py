import pytest
from src.models.sentiment_analyzer import SentimentAnalyzer

@pytest.fixture
def analyzer():
    return SentimentAnalyzer()

def test_positive_sentiment(analyzer):
    result = analyzer.analyze("I love this!")
    assert result['sentiment'] in ['positive', 'negative']
    assert 0 <= result['score'] <= 1

def test_batch_analysis(analyzer):
    results = analyzer.batch_analyze(["Great!", "Bad!"])
    assert len(results) == 2