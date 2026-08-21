from typing import Dict, Any, List


class CouponEngine:
    def fetch(self, offer: Dict[str, Any]) -> List[Dict[str, Any]]:
        retailer = offer.get("retailer", "")
        coupons = []
        if retailer == "RetailerA":
            coupons.append({"code": "SAVE100", "value": 100.0})
        if offer.get("base_price", 0.0) > 700:
            coupons.append({"code": "SHIPFREE", "value": offer.get("shipping_cost", 0.0)})
        return coupons

    def validate(self, offer: Dict[str, Any], coupons: List[Dict[str, Any]], user_context: Dict[str, Any]) -> List[Dict[str, Any]]:
        valid = []
        for c in coupons:
            valid.append(c)
        return valid

    def optimize(self, offer: Dict[str, Any], coupons: List[Dict[str, Any]]) -> Dict[str, Any]:
        coupons_sorted = sorted(coupons, key=lambda x: x.get("value", 0.0), reverse=True)
        applied = []
        remaining = offer.get("base_price", 0.0) + offer.get("shipping_cost", 0.0)
        for c in coupons_sorted:
            v = float(c.get("value", 0.0))
            if v <= remaining:
                applied.append(c)
                remaining -= v
        result = {**offer, "coupons_applied": applied}
        return result
