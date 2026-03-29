import os
import logging
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

class Config:
    API_KEY = os.getenv("BINANCE_API_KEY")
    API_SECRET = os.getenv("BINANCE_API_SECRET")
    
    # Binance Futures Testnet Base URL
    # python-binance handles this via the 'testnet' flag in the Client,
    # but we'll keep it here for reference.
    BASE_URL = "https://testnet.binancefuture.com"
    
    @classmethod
    def validate(cls):
        if not cls.API_KEY or not cls.API_SECRET:
            logging.error("BINANCE_API_KEY or BINANCE_API_SECRET not found in environment variables.")
            return False
        return True
