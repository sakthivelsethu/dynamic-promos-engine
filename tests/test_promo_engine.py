from app.models import User, Product
from app.promo_engine import PromoEngine

def test_high_intent_discount():
    user = User("user1", viewed_count=5, added_to_cart=True)
    product = Product("product1", base_price=1000, cost_price=600)

    engine = PromoEngine()
    promo = engine.decide_promo(user, product, [950, 970])

    assert promo["type"] == "DISCOUNT"


def test_low_intent_no_promo():
    user = User("user2", viewed_count=1, added_to_cart=False)
    product = Product("product2", base_price=500, cost_price=450)

    engine = PromoEngine()
    promo = engine.decide_promo(user, product, [])

    assert promo["type"] == "NONE"