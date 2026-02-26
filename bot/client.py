import os
from binance.client import Client
from dotenv import load_dotenv
from .logging_config import setup_logger

load_dotenv()
logger = setup_logger()

class BinanceFuturesClient:
    def __init__(self):
        try:
            self.client = Client(
                os.getenv("BINANCE_API_KEY"),
                os.getenv("BINANCE_API_SECRET"),
            )

            # Correct Futures Testnet Endpoint
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

            logger.info("Binance Futures Testnet Client initialized.")

        except Exception as e:
            logger.error(f"Client Initialization Failed: {e}")
            raise

    def get_client(self):
        return self.client