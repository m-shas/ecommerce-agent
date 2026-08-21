from typing import Dict, Any


class CheckoutService:
    def authorize(self, user_context: Dict[str, Any]) -> Dict[str, Any]:
        return {"token": "session-token"}

    def purchase(self, offer: Dict[str, Any], session: Dict[str, Any]) -> Dict[str, Any]:
        total = offer.get("effective_total")
        return {"status": "success", "order_id": f"ORD-{offer.get('retailer', '')}-001", "total_charged": total}
