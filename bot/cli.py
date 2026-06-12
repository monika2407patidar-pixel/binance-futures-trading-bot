import argparse
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import validate_inputs

# 🔴 REPLACE THESE WITH YOUR TESTNET KEYS
API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--qty", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_inputs(args.symbol, args.side, args.type, args.qty, args.price)

        client = BinanceClient(API_KEY, API_SECRET).get_client()

        print("\n📌 Order Summary")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.qty}")
        print(f"Price: {args.price}")

        place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.qty,
            price=args.price
        )

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()