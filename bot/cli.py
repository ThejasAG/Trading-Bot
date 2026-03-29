import argparse
import logging
import sys
from bot.validators import validate_symbol, validate_order_params
from bot.orders import OrderManager
from bot.config import Config
import bot.logging_config  # This initializes logging

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot CLI")
    
    parser.add_argument("--symbol", type=str.upper, required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str.upper, choices=["BUY", "SELL"], required=True, help="Order side (BUY/SELL)")
    parser.add_argument("--type", type=str.upper, choices=["MARKET", "LIMIT", "STOP_MARKET", "STOP_LIMIT"], required=True, help="Order type")
    parser.add_argument("--quantity", type=float, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=float, help="Price for LIMIT or STOP_LIMIT orders")
    parser.add_argument("--stop_price", type=float, help="Stop price for STOP orders")

    args = parser.parse_args()

    # Step 1: Validate symbolic format
    if not validate_symbol(args.symbol):
        sys.exit(1)

    # Step 2: Validate order parameters
    if not validate_order_params(args.side, args.type, args.quantity, args.price):
        sys.exit(1)

    # Step 3: Check configuration
    if not Config.validate():
        print("\n[ERROR] Binance API Key or Secret not set in environment.")
        print("Please set BINANCE_API_KEY and BINANCE_API_SECRET.")
        print("Example: export BINANCE_API_KEY='your_key'")
        sys.exit(1)

    # Step 4: Place order
    print(f"\n🚀 Order Request Summary:")
    print(f"   Symbol:   {args.symbol}")
    print(f"   Side:     {args.side}")
    print(f"   Type:     {args.type}")
    print(f"   Quantity: {args.quantity}")
    if args.price:
        print(f"   Price:    {args.price}")
    if args.stop_price:
        print(f"   Stop:     {args.stop_price}")
    print("-" * 30)

    try:
        manager = OrderManager()
        response = manager.place_order(
            args.symbol, 
            args.side, 
            args.type, 
            args.quantity, 
            args.price,
            args.stop_price
        )
        
        summary = manager.get_order_summary(response)
        
        print("\n✅ Order Placed Successfully!")
        print(f"   Order ID:     {summary['orderId']}")
        print(f"   Status:       {summary['status']}")
        print(f"   Executed Qty: {summary['executedQty']}")
        print(f"   Avg Price:    {summary['avgPrice']}")
        
    except Exception as e:
        print(f"\n❌ Order Failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
