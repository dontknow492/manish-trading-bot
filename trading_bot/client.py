import os
import time
import random
from binance.client import Client
from binance.exceptions import BinanceAPIException as ClientError
from loguru import logger


class BinanceClientWrapper:
    """
    A unified interface for trading.

    Intuition:
    This class acts as a "switchboard".
    - If TRADING_MODE is 'PAPER', it routes orders to a fake internal simulator.
    - If TRADING_MODE is 'REAL', it routes orders to the actual Binance API.

    This prevents you from accidentally losing money while testing logic.
    """

    def __init__(self, api_key, api_secret, mode='PAPER', testnet=True):
        self.mode = mode.upper()
        self.testnet = testnet

        logger.info(f"Initializing Client in {self.mode} mode (Testnet: {self.testnet})")

        if self.mode == 'REAL':
            self.client = Client(api_key, api_secret, testnet=testnet)
        else:
            self.client = MockBinanceClient()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        logger.info(f"[{self.mode}] Attempting to place {side} {order_type} for {quantity} {symbol}")

        try:
            # Ensure quantity and price are numbers for internal logic
            f_qty = float(quantity)
            f_price = float(price) if price else None

            if self.mode == 'REAL':
                return self._place_real_order(symbol, side, order_type, f_qty, f_price)
            else:
                return self.client.create_mock_order(symbol, side, order_type, f_qty, f_price)
        except ClientError as e:
            logger.error(f"Binance API Error: {e.message}")
            raise e
        except Exception as e:
            logger.error(f"System Error: {str(e)}")
            raise e

    def _place_real_order(self, symbol, side, order_type, quantity, price):
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': str(quantity)  # Binance API usually expects strings or specific decimals
        }

        if order_type.upper() == 'LIMIT':
            if not price:
                raise ValueError("Price is required for LIMIT orders")
            params['price'] = str(price)
            params['timeInForce'] = 'GTC'

        return self.client.futures_create_order(**params)


class MockBinanceClient:
    """
    Simulates Binance responses without touching the network.
    """

    def create_mock_order(self, symbol, side, order_type, quantity, price=None):
        time.sleep(0.5)
        order_id = random.randint(10000000, 99999999)

        # We ensure quantity and price are floats here to avoid the __round__ error
        q = float(quantity)
        p = float(price) if price else 45000.00 + random.uniform(-50, 50)

        return {
            "orderId": order_id,
            "symbol": symbol.upper(),
            "status": "FILLED",
            "price": str(p),
            "avgPrice": str(round(p, 2)),  # This is where it crashed before!
            "origQty": str(q),
            "executedQty": str(q),
            "cumQuote": str(round(q * p, 2)),
            "type": order_type.upper(),
            "side": side.upper()
        }