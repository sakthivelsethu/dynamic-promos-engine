from app.models import User, Product
from app.promo_engine import PromoEngine

def main():
    user = User(user_id="u123", viewed_count=4, added_to_cart=True)
    product = Product(product_id="p456", base_price=1000, cost_price=600)
    competitor_prices = [980.50, 1020.50, 990.50]

    engine = PromoEngine()
    promo = engine.decide_promo(user, product, competitor_prices)

    print("Promo Decision:", promo)

if __name__ == "__main__":
    main()