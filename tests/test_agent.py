import unittest
from src.agent import Agent
from src.agent.services import SearchService, PriceEngine, CouponEngine, CheckoutService, NotificationService, OrderTrackingService


class TestAgent(unittest.TestCase):
    def setUp(self):
        self.agent = Agent(
            search=SearchService(),
            price_engine=PriceEngine(),
            coupon_engine=CouponEngine(),
            checkout=CheckoutService(),
            notify=NotificationService(),
            tracking=OrderTrackingService(),
        )

    def test_effective_price(self):
        offer = {"base_price": 500.0, "shipping_cost": 20.0, "coupons_applied": [{"code": "SAVE50", "value": 50.0}]}
        total = self.agent.price_engine.effective_price(offer)
        self.assertEqual(total, 470.0)

    def test_best_offer(self):
        offer = self.agent.best_offer("Laptop", {"weight_price": 0.7, "weight_rating": 0.3})
        self.assertIsNotNone(offer)
        self.assertIn("retailer", offer)

    def test_checkout_flow(self):
        offer = self.agent.best_offer("Laptop", {"weight_price": 0.7, "weight_rating": 0.3})
        result = self.agent.checkout_offer(offer, {"user_id": "u1"})
        self.assertIn("order_id", result)
        self.assertEqual(result["details"]["status"], "success")


if __name__ == "__main__":
    unittest.main()
