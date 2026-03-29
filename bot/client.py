import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.config import Config

class BinanceFuturesClient:
    def __init__(self):
        self.client = None
        
    def connect(self):
        """Initialize and connect to Binance Futures Testnet."""
        if not Config.validate():
            raise ValueError("Invalid configuration. Check your environment variables.")
        
        try:
            # Initialize client with testnet=True for Testnet
            self.client = Client(Config.API_KEY, Config.API_SECRET, testnet=True)
            # Ensure we are using the futures endpoint
            # python-binance uses the REST API for futures through client.futures_* methods
            logging.info("Successfully initialized Binance client for Testnet.")
        except Exception as e:
            logging.error(f"Failed to connect to Binance: {str(e)}")
            raise

    def get_futures_client(self):
        if not self.client:
            self.connect()
        return self.client
