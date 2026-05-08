import argparse
from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_input

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_input(args.symbol, args.side, args.type, args.quantity, args.price)
        client = get_binance_client()
        place_order(client, args.symbol, args.side, args.type, args.quantity, args.price)
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()