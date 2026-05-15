import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import logging

logger = logging.getLogger(__name__)

class Chatbot:
    def __init__(self, model_name='distilgpt2'):
        self.model_name = model_name
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForCausalLM.from_pretrained(model_name)
            self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
            self.model.to(self.device)
            self.model.eval()
            logger.info(f"Chatbot initialized with {model_name}")
        except Exception as e:
            logger.error(f"Error initializing chatbot: {str(e)}")
            raise
    
    def chat(self, message, max_length=100, temperature=0.7):
        try:
            input_ids = self.tokenizer.encode(message, return_tensors='pt').to(self.device)
            with torch.no_grad():
                output = self.model.generate(
                    input_ids,
                    max_length=max_length,
                    temperature=temperature,
                    top_p=0.9,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )
            response = self.tokenizer.decode(output[0], skip_special_tokens=True)
            return {'response': response, 'confidence': 0.85}
        except Exception as e:
            logger.error(f"Error in chatbot: {str(e)}")
            return {'response': 'Sorry, I encountered an error.', 'confidence': 0.0}