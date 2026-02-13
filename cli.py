import argparse
import logging
from bot.orders import place_market_order, place_limit_order


logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)


parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()
logging.info(f"CLI request: {args}")


if args.type == "LIMIT" and args.price is None:
    print("ERROR: LIMIT order requires --price")
    exit(1)

print("\nOrder Request Summary")
print("---------------------")
print(f"Symbol   : {args.symbol}")
print(f"Side     : {args.side}")
print(f"Type     : {args.type}")
print(f"Quantity : {args.quantity}")
print(f"Price    : {args.price}")

try:
    if args.type == "MARKET":
        response = place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )

    elif args.type == "LIMIT":
        response = place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\nOrder Response")
    print("--------------")
    print(response)

    print("\nSUCCESS: Order placed")

except Exception as e:
    print("\nFAILED:", str(e))





