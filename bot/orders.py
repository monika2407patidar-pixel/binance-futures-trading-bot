from bot.logging_config import logger

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(
            f"Placing {order_type} {side} order | Symbol={symbol}, Qty={quantity}, Price={price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        else:
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        print("\n✅ Order Placed Successfully")
        print("Status:", order.get("status"))
        print("Executed Quantity:", order.get("executedQty"))
        print("Average Price:", order.get("avgPrice", "N/A"))
        print("Client Order ID:", order.get("clientOrderId", "N/A"))

        logger.info(f"Order Response: {order}")
        return order

    except Exception as e:
        logger.error(f"Order Failed: {str(e)}")
        print("\n❌ Order Failed:", str(e))