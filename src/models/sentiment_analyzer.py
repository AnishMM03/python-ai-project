from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    def __init__(self, model_name='distilbert-base-uncased-finetuned-sst-2-english'):
        self.model_name = model_name
        try:
            self.classifier = pipeline('sentiment-classification', model=model_name)
            logger.info(f"Sentiment Analyzer initialized")
        except Exception as e:
            logger.error(f"Error initializing sentiment analyzer: {str(e)}")
            raise
    
    def analyze(self, text):
        try:
            result = self.classifier(text)[0]
            sentiment_map = {'POSITIVE': 'positive', 'NEGATIVE': 'negative', 'NEUTRAL': 'neutral'}
            return {'sentiment': sentiment_map.get(result['label'], result['label'].lower()), 'score': round(result['score'], 4)}
        except Exception as e:
            logger.error(f"Error in sentiment analysis: {str(e)}")
            return {'sentiment': 'unknown', 'score': 0.0}
    
    def batch_analyze(self, texts):
        return [self.analyze(text) for text in texts]