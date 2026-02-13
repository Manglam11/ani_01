import logging
from bot.client import get_client

logger = logging.getLogger(__name__)


def place_market_order(symbol: str, side: str, quantity: float):
    try:
        client = get_client()

        logger.info(f"Placing MARKET order {side} {symbol} qty={quantity}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Order success: {response}")
        return response

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        raise


def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    try:
        client = get_client()

        logger.info(f"Placing LIMIT order {side} {symbol} qty={quantity} price={price}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"Limit order success: {response}")
        return response

    except Exception as e:
        logger.error(f"Limit order failed: {str(e)}")
        raise


if __name__ == "__main__":
    logging.basicConfig(
        filename="bot.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    print("Testing orders...")

    m = place_market_order("BTCUSDT", "BUY", 0.002)
    print("Market:", m)

    l = place_limit_order("BTCUSDT", "BUY", 0.002, 50000)
    print("Limit:", l)
