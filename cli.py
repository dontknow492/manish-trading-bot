import argparse
import sys
import os
from dotenv import load_dotenv
from loguru import logger

# Add root directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from trading_bot.client import BinanceClientWrapper
from trading_bot.validators import validate_order_input
from trading_bot.logging_config import setup_logging

# Load environment variables
load_dotenv()


def main():
    # 1. Setup Loguru
    setup_logging()

    # 2. Argument Parsing
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot (Loguru + Python-Binance)")

    parser.add_argument('--symbol', type=str, help="Trading Pair (e.g., BTCUSDT)")
    parser.add_argument('--side', type=str, choices=['BUY', 'SELL'], help="Order Side")
    parser.add_argument('--type', type=str, choices=['MARKET', 'LIMIT'], dest='order_type', help="Order Type")
    parser.add_argument('--quantity', type=float, help="Quantity to trade")
    parser.add_argument('--price', type=float, help="Price (Required for LIMIT orders)")

    args = parser.parse_args()

    # Interactive Mode
    if not any(vars(args).values()):
        print("\n--- Interactive Mode ---")
        args.symbol = input("Enter Symbol (e.g., BTCUSDT): ").strip() or "BTCUSDT"
        args.side = input("Enter Side (BUY/SELL): ").strip() or "BUY"
        args.order_type = input("Enter Type (MARKET/LIMIT): ").strip() or "LIMIT"
        args.quantity = input("Enter Quantity: ").strip() or "0.001"

        if args.order_type.upper() == 'LIMIT':
            args.price = input("Enter Price: ").strip() or "50000"
        else:
            args.price = None

    # 3. Validation
    validation_errors = validate_order_input(
        args.symbol, args.side, args.order_type, args.quantity, args.price
    )

    if validation_errors:
        logger.warning(f"Validation failed: {validation_errors}")
        for err in validation_errors:
            print(f"❌ {err}")
        sys.exit(1)

    # 4. Configuration & Client Init
    api_key = os.getenv("BINANCE_API_KEY", "")
    api_secret = os.getenv("BINANCE_API_SECRET", "")

    # Get Trading Mode (Default to PAPER if not set)
    trading_mode = os.getenv("TRADING_MODE", "PAPER").upper()

    # Check if we should use Binance Testnet (Default to True for safety)
    use_testnet = os.getenv("BINANCE_TESTNET", "True").lower() == "true"

    if trading_mode == 'REAL' and (not api_key or not api_secret):
        logger.critical("REAL mode requires API credentials in .env")
        sys.exit(1)

    print(f"\n🔧 Mode: {trading_mode} | Testnet: {use_testnet}")

    try:
        client = BinanceClientWrapper(api_key, api_secret, mode=trading_mode, testnet=use_testnet)

        # 5. Execute Order
        response = client.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )

        # 6. Pretty Print Result
        print("\n✅ Order Placed Successfully!")
        print("-" * 30)
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        print(f"Avg Price    : {response.get('avgPrice')}")
        print("-" * 30)

        logger.info(f"Order Placed: {response}, Order ID: {response.get('orderId')}")

    except Exception as e:
        print(f"\n❌ Execution Failed. Check logs/trading_bot.log for details.")
        logger.error(f"Execution Failed: {str(e)}")
        # Error is already logged in client.py


if __name__ == "__main__":
    main()