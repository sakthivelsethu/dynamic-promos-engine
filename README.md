Dynamic Promotions Engine for E-Commerce
This engine dynamically decides promotional offers for users on an e-commerce platform based in user browsing behaviours, competitor pricing, and product margin safety.

Features
- Dynamic promo decisioning (Discount / Free Shipping / No Promo)
- User intent modelling based on browsing behaviour
- Competitor price awareness
- Margin-safe discounting

User intent score:
	- viewed_count = 5 -> 5 / 5 = 1.0
	- added_to_cart = True -> +0.3
	- capped at 1.0 -> intent = 1.0
	
price competitiveness score:
	- avg competitor price = (950 + 970)
	- our price = 1000
	- score = 960 / 1000 = 0.96
	
Promo score:
    - promo_score = (0.6 * intent) + (0.4 * pricing_score)
	- promo_score = (0.6 * 1.0) + (0.4 * 0.96) = 0.984