from app.config import PROMO_CONFIG
from app.user_activity import user_intenet_score
from app.pricing import price_competitiveness_score

class PromoEngine:
    def decide_promo(self, user, product, competitor_prices: list[float]) -> dict:
        intent = user_intenet_score(user.viewed_count, user.added_to_cart)
        pricing_score = price_competitiveness_score(product.base_price, competitor_prices)

        promo_score = (0.6 * intent) + (0.4 * pricing_score)

        max_discount = PROMO_CONFIG["max_discount_pct"]
        min_margin = PROMO_CONFIG["min_margin_pct"]

        max_allowed_discount = max(0, ((product.base_price - product.cost_price) / product.base_price * 100) - min_margin)

        if promo_score >= PROMO_CONFIG["score_thresholds"]["high"]:
            discount = min(max_discount, max_allowed_discount)
            return {"type": "DISCOUNT", "value": f"{int(discount)}% OFF"}

        if promo_score >= PROMO_CONFIG["score_thresholds"]["medium"]:
            return {"type": "FREE_SHIPPING", "value": "Free Shipping"}

        return {"type": "NONE", "value": "No Promo"}