import sys
from loguru import logger
import os


def setup_logging():
    """
    Configures the logging system using Loguru.

    Intuition:
    Loguru is like a "smart" flight recorder. Unlike the standard library,
    it handles formatting, colors, and file rotation automatically with
    much less boilerplate code.
    """

    # Ensure logs directory exists
    if not os.path.exists('logs'):
        os.makedirs('logs')

    # Remove the default handler to prevent double logging
    logger.remove()

    # 1. Console Handler (Immediate feedback)
    # We use a custom format to make it readable
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{message}</cyan>",
        level="INFO"
    )

    # 2. File Handler (Permanent record)
    # Rotation: '5 MB' means start a new file when this one reaches 5MB
    # Retention: '10 days' means delete logs older than 10 days
    logger.add(
        "logs/trading_bot.log",
        rotation="5 MB",
        retention="10 days",
        level="DEBUG",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
    )

    return logger