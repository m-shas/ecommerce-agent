import uuid
from typing import List, Dict, Any, Optional
from .services.search import SearchService
from .services.price import PriceEngine
from .services.coupon import CouponEngine
from .services.checkout import CheckoutService
from .services.notification import NotificationService
from .services.tracking import OrderTrackingService


class Agent:
    def __init__(
        self,
        search: SearchService,
        price_engine: PriceEngine,
        coupon_engine: CouponEngine,
        checkout: CheckoutService,
        notify: NotificationService,
        tracking: OrderTrackingService,
    ):
        self.search = search
        self.price_engine = price_engine
        self.coupon_engine = coupon_engine
        self.checkout = checkout
        self.notify = notify
        self.tracking = tracking

    def find_products(self, query: str, preferences: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        offers = self.search.search(query)
        normalized = self.search.normalize(offers)
        ranked = self.price_engine.rank(normalized, preferences or {})
        return ranked

    def best_offer(self, query: str, preferences: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        ranked = self.find_products(query, preferences)
        return ranked[0] if ranked else None

    def optimize_with_coupons(self, offer: Dict[str, Any], user_context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        coupons = self.coupon_engine.fetch(offer)
        validated = self.coupon_engine.validate(offer, coupons, user_context or {})
        optimized = self.coupon_engine.optimize(offer, validated)
        total = self.price_engine.effective_price(optimized)
        optimized["effective_total"] = total
        return optimized

    def checkout_offer(self, offer: Dict[str, Any], user_context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        optimized = self.optimize_with_coupons(offer, user_context)
        session = self.checkout.authorize(user_context or {})
        result = self.checkout.purchase(optimized, session)
        order_id = result.get("order_id") or str(uuid.uuid4())
        self.notify.send(user_context or {}, {"type": "order_confirmation", "order_id": order_id})
        self.tracking.track(order_id, result)
        return {"order_id": order_id, "details": result, "optimized": optimized}
