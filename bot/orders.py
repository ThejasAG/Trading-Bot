import logging
from binance.exceptions import BinanceAPIException, BinanceOrderException
from bot.client import BinanceFuturesClient

class OrderManager:
    def __init__(self):
        self.client_wrapper = BinanceFuturesClient()

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        """
        Place an order on Binance Futures.
        Supports MARKET, LIMIT, STOP_MARKET, STOP_LIMIT.
        """
        try:
            client = self.client_wrapper.get_futures_client()
            
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity,
            }

            if order_type == 'LIMIT':
                params['price'] = str(price)
                params['timeInForce'] = 'GTC'  # Good Till Cancelled
            elif order_type == 'STOP_LIMIT':
                params['price'] = str(price)
                params['stopPrice'] = str(stop_price)
                params['timeInForce'] = 'GTC'
            elif order_type == 'STOP_MARKET':
                params['stopPrice'] = str(stop_price)

            logging.info(f"Placing {order_type} {side} order for {quantity} {symbol}")
            
            # Use futures_create_order for USDT-M Futures
            response = client.futures_create_order(**params)
            
            logging.info(f"Order placed successfully: {response.get('orderId')}")
            return response

        except BinanceAPIException as e:
            logging.error(f"Binance API Error: {e.status_code} - {e.message}")
            raise
        except BinanceOrderException as e:
            logging.error(f"Binance Order Error: {e.message}")
            raise
        except Exception as e:
            logging.error(f"Unexpected error placing order: {str(e)}")
            raise

    def get_order_summary(self, response):
        """Format the order response for display."""
        return {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice") or response.get("price", "N/A"),
            "symbol": response.get("symbol"),
            "side": response.get("side"),
            "type": response.get("type")
        }
