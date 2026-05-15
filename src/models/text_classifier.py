from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

class TextClassifier:
    def __init__(self, model_name='distilbert-base-uncased-finetuned-mnli'):
        self.model_name = model_name
        try:
            self.classifier = pipeline('zero-shot-classification', model=model_name)
            self.categories = ['technology', 'sports', 'politics', 'entertainment', 'business', 'health']
            logger.info(f"Text Classifier initialized")
        except Exception as e:
            logger.error(f"Error initializing text classifier: {str(e)}")
            raise
    
    def classify(self, text, categories=None):
        try:
            cats = categories or self.categories
            result = self.classifier(text, cats)
            return {'category': result['labels'][0], 'confidence': round(result['scores'][0], 4)}
        except Exception as e:
            logger.error(f"Error in text classification: {str(e)}")
            return {'category': 'unknown', 'confidence': 0.0}
    
    def batch_classify(self, texts, categories=None):
        return [self.classify(text, categories) for text in texts]