import logging
import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from core.database import CloudStorageManager

os.makedirs("storage", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("storage/activity.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("ProductionEngine")

class FuturesExchangeClient:
    def __init__(self, key: str, secret: str):
        if not key or not secret:
            raise ValueError("API Keys are not loaded properly.")
        
        self.engine = Client(key, secret, testnet=True)
        self.db = CloudStorageManager()
        
        self.engine.get_server_time()
        logger.info("Connected to Binance Futures Testnet and Cloud Database.")

    def execute_trade(self, ticker: str, action: str, style: str, size: float, rate: float = None):
        ticker = ticker.upper()
        action = action.upper()
        style = style.upper()

        logger.info(f"Dispatching live request: {action} {size} {ticker} via {style}")

        try:
            payload = {
                "symbol": ticker,
                "side": action,
                "type": style,
                "quantity": size
            }

            if style == "LIMIT":
                if not rate:
                    raise ValueError("LIMIT type requires a valid asset execution price.")
                payload["price"] = str(rate)
                payload["timeInForce"] = "GTC"

            response = self.engine.futures_create_order(**payload)
            
            order_id = response.get("orderId")
            status = response.get("status")
            filled_qty = float(response.get("executedQty", size))
            
            raw_avg_price = response.get("avgPrice")
            avg_price = float(raw_avg_price) if raw_avg_price and float(raw_avg_price) > 0 else (rate if rate else 0.0)

            logger.info(f"Success. Network ID: {order_id} | Status: {status}")

            # Persist directly into online PostgreSQL database
            self.db.save_order(order_id, ticker, action, style, filled_qty, avg_price, status)

            return True, response

        except BinanceAPIException as error:
            fault = f"API Error [{error.code}]: {error.message}"
            logger.error(fault)
            return False, fault
        except Exception as error:
            fault = f"System Error: {str(error)}"
            logger.error(fault)
            return False, fault