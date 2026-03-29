import re
import logging

def validate_symbol(symbol: str) -> bool:
    """Validate Binance Futures symbol format (e.g., BTCUSDT)."""
    if not symbol:
        logging.error("Symbol is empty.")
        return False
    # Simple check for alphanumeric uppercase
    if not re.match(r"^[A-Z0-9]{3,12}$", symbol):
        logging.error(f"Invalid symbol format: {symbol}")
        return False
    return True

def validate_order_params(side: str, order_type: str, quantity: float, price: float = None) -> bool:
    """Validate order parameters side, type, quantity and price."""
    valid_sides = ["BUY", "SELL"]
    valid_types = ["MARKET", "LIMIT", "STOP_MARKET", "STOP_LIMIT"]
    
    if side not in valid_sides:
        logging.error(f"Invalid side: {side}. Must be {valid_sides}")
        return False
    
    if order_type not in valid_types:
        logging.error(f"Invalid order type: {order_type}. Must be {valid_types}")
        return False
        
    if quantity <= 0:
        logging.error(f"Quantity must be greater than 0. Received: {quantity}")
        return False
        
    if order_type in ["LIMIT", "STOP_LIMIT"] and (price is None or price <= 0):
        logging.error(f"Price is required and must be greater than 0 for {order_type} orders.")
        return False
        
    return True
