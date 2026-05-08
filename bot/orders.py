from bot.logging_config import logger

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(f"Placing {order_type} {side} for {symbol}")

        if order_type.upper() == "MARKET":
            response = client.futures_create_order(
                symbol = symbol.upper(),
                side = side.upper(),
                type = "MARKET",
                quantity = quantity
            )
        else:
            response = client.futures_create_order(
                symbol = symbol.upper(),
                side = side.upper(),
                type = "LIMIT",
                timeInForce = "GTC",
                quantity = quantity,
                price = price
            )
        
        logger.info(f"Order Successful: {response['orderId']}")
        return response

    except Exception as e:
        logger.error(f"Order Failed: {e}")
        return None