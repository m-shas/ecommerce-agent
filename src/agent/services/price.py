from typing import Dict, Any, List


class PriceEngine:
    def effective_price(self, offer: Dict[str, Any]) -> float:
        base = float(offer.get("base_price", 0.0))
        shipping = float(offer.get("shipping_cost", 0.0))
        coupon_total = sum(c.get("value", 0.0) for c in offer.get("coupons_applied", []))
        return max(0.0, base + shipping - coupon_total)

    def rank(self, offers: List[Dict[str, Any]], preferences: Dict[str, Any]) -> List[Dict[str, Any]]:
        weight_price = float(preferences.get("weight_price", 0.7))
        weight_rating = float(preferences.get("weight_rating", 0.3))
        ranked = []
        for o in offers:
            score = -(o.get("base_price", 0.0)) * weight_price + o.get("rating", 0.0) * 10.0 * weight_rating
            ranked.append({**o, "score": score})
        return sorted(ranked, key=lambda x: x["score"], reverse=True)
