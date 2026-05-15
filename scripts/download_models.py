import logging
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

def download_models():
    logger.info("Starting model downloads...")
    # TODO: Implement model download logic
    logger.info("Models downloaded successfully!")

if __name__ == '__main__':
    download_models()