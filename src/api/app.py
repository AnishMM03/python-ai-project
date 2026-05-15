from flask import Flask, request, jsonify
from src.models.chatbot import Chatbot
from src.models.sentiment_analyzer import SentimentAnalyzer
from src.models.text_classifier import TextClassifier
from src.utils.logger import setup_logger

app = Flask(__name__)
logger = setup_logger(__name__)

chatbot = None
sentiment_analyzer = None
text_classifier = None

def init_models():
    global chatbot, sentiment_analyzer, text_classifier
    try:
        chatbot = Chatbot()
        sentiment_analyzer = SentimentAnalyzer()
        text_classifier = TextClassifier()
        logger.info("All models initialized")
    except Exception as e:
        logger.error(f"Error initializing models: {str(e)}")

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'version': '1.0.0'}), 200

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        message = data.get('message', '')
        if not message:
            return jsonify({'error': 'Message required'}), 400
        response = chatbot.chat(message)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sentiment', methods=['POST'])
def analyze_sentiment():
    try:
        data = request.get_json()
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'Text required'}), 400
        result = sentiment_analyzer.analyze(text)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/classify', methods=['POST'])
def classify_text():
    try:
        data = request.get_json()
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'Text required'}), 400
        result = text_classifier.classify(text)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    init_models()
    app.run(host='0.0.0.0', port=5000, debug=True)