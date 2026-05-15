import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DEBUG = False
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

MODEL_CONFIG = {
    'transformer_model': 'distilbert-base-uncased',
    'max_seq_length': 512,
    'batch_size': 32,
    'learning_rate': 2e-5,
    'epochs': 3,
}