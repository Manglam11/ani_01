import argparse
import logging
import sys
from bot.orders import place_market_order, place_limit_order


logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# <----------- ARG MODE ----------->
def arg_mode():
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
    return args.symbol, args.side, args.type, args.quantity, args.price

# <----------- INTERACTIVE MODE ----------->
def interactive_mode():
    print("Interactive Trading Mode\n")

    symbol = input("Enter symbol (eg BTCUSDT): ").upper()
    side = input("Side (BUY/SELL): ").upper()
    order_type = input("Order type (MARKET/LIMIT): ").upper()
    quantity = float(input("Quantity: "))

    price = None
    if order_type == "LIMIT":
        price = float(input("Price: "))

    return symbol, side, order_type, quantity, price

if len(sys.argv) == 1:
    symbol, side, order_type, quantity, price = interactive_mode()
else:
    symbol, side, order_type, quantity, price = arg_mode()


# ----------- VALIDATION -----------

if order_type == "LIMIT" and price is None:
    print("ERROR: LIMIT order requires price")
    exit(1)

# ----------- SUMMARY -----------

print("\nOrder Request Summary")
print("---------------------")
print(f"Symbol   : {symbol}")
print(f"Side     : {side}")
print(f"Type     : {order_type}")
print(f"Quantity : {quantity}")
print(f"Price    : {price}")

# ----------- EXECUTION -----------

try:
    if order_type == "MARKET":
        response = place_market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        response = place_limit_order(symbol, side, quantity, price)

    print("\nOrder Response")
    print("--------------")
    print(response)

    print("\nSUCCESS: Order placed")

except Exception as e:
    print("\nFAILED:", str(e))
    logging.error(str(e))




