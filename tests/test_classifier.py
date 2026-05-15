import pytest
from src.models.text_classifier import TextClassifier

@pytest.fixture
def classifier():
    return TextClassifier()

def test_classifier_init(classifier):
    assert classifier.model_name is not None
    assert len(classifier.categories) > 0

def test_classify_text(classifier):
    result = classifier.classify("AI news")
    assert 'category' in result
    assert 'confidence' in result