from dataclasses import dataclass

@dataclass
class User:
    user_id: str
    viewed_count: int
    added_to_cart: bool

@dataclass
class Product:
    product_id: str
    base_price: float
    cost_price: float

@dataclass
class CompetitorPrice:
    competitor_name: str
    price: float
  