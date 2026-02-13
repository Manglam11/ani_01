import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

print(f"Order Summary\nSymbol: {args.symbol}\nSide: {args.side}\n"
      f"Type: {args.type}\nQuantity: {args.quantity}\nPrice: {args.price}")

