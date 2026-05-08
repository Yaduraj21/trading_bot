def validate_input(symbol, side, order_type, quantity, price):

    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT")
    
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
        
    if order_type.upper() == "LIMIT" and not price:
        raise ValueError("LIMIT orders require a price")
    
    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0")