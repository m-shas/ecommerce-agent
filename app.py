import sys
from typing import Dict, Any
from src.agent import Agent
from src.agent.services import SearchService, PriceEngine, CouponEngine, CheckoutService, NotificationService, OrderTrackingService


def run(query: str, preferences: Dict[str, Any]) -> Dict[str, Any]:
    agent = Agent(
        search=SearchService(),
        price_engine=PriceEngine(),
        coupon_engine=CouponEngine(),
        checkout=CheckoutService(),
        notify=NotificationService(),
        tracking=OrderTrackingService(),
    )
    offer = agent.best_offer(query, preferences)
    if not offer:
        return {"status": "no_results"}
    result = agent.checkout_offer(offer, {"channel": "cli"})
    return result


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "Smartphone"
    prefs = {"weight_price": 0.8, "weight_rating": 0.2}
    output = run(q, prefs)
    print(output)
