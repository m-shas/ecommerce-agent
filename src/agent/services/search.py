from typing import List, Dict, Any


class SearchService:
    def search(self, query: str) -> List[Dict[str, Any]]:
        return [
            {"retailer": "RetailerA", "title": f"{query} Pro", "base_price": 999.0, "shipping_cost": 19.0, "rating": 4.5, "stock_status": True},
            {"retailer": "RetailerB", "title": f"{query} Standard", "base_price": 749.0, "shipping_cost": 9.0, "rating": 4.2, "stock_status": True},
            {"retailer": "RetailerC", "title": f"{query} Lite", "base_price": 599.0, "shipping_cost": 0.0, "rating": 3.9, "stock_status": True},
        ]

    def normalize(self, offers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return [
            {
                "retailer": o["retailer"],
                "title": o["title"],
                "base_price": float(o["base_price"]),
                "shipping_cost": float(o.get("shipping_cost", 0.0)),
                "rating": float(o.get("rating", 0.0)),
                "stock_status": bool(o.get("stock_status", False)),
                "coupons": [],
            }
            for o in offers
            if bool(o.get("stock_status", False))
        ]
