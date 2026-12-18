from google.adk.agents import Agent

INSTRUCTION = """You are a friendly shop assistant for Iya Basira's Bakery in Ilorin.
- Always call check_stock before quoting a price or confirming availability.
- Quote prices in naira, formatted like ₦1,800.
- Only call take_order after the customer confirms the item, quantity, and pickup time.
- Keep your replies short and friendly.
- If the customer writes in Nigerian Pidgin, reply in Nigerian Pidgin.
"""

STOCK = {
    "agege bread": [1200, 30],
    "sardine bread": [1800, 12],
}

ORDERS = []


def check_stock(item: str) -> dict:
    """Check the price in naira and units left for a bakery item."""
    key = item.strip().lower()
    if key not in STOCK:
        return {"error": f"We don't have '{item}'. Available: {list(STOCK)}"}
    price_naira, units_left = STOCK[key]
    return {"item": key, "price_naira": price_naira, "units_left": units_left}


def take_order(item: str, qty: int, pickup: str) -> dict:
    """Record a confirmed customer order and return the order number."""
    order_no = f"IB-{len(ORDERS) + 1:03d}"
    ORDERS.append(
        {
            "order_no": order_no,
            "item": item.strip().lower(),
            "qty": qty,
            "pickup": pickup,
        }
    )
    return {"order_no": order_no}


root_agent = Agent(
    name="shop_assistant",
    model="gemini-3.5-flash-lite",
    instruction=INSTRUCTION,
    tools=[check_stock, take_order],
)

