"""Curated recipe pools per dietary preset.

Each recipe is a tuple of (name, course, ingredients).
Ingredients use a normalized vocabulary so the aggregator can sum quantities.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Recipe:
    name: str
    course: str
    ingredients: tuple[tuple[str, float, str], ...]


HIGH_PROTEIN: tuple[Recipe, ...] = (
    Recipe("Greek yogurt parfait", "breakfast", (("greek yogurt", 1.0, "cup"), ("berries", 0.5, "cup"), ("granola", 0.25, "cup"))),
    Recipe("Egg white omelet with spinach", "breakfast", (("egg whites", 4.0, "ea"), ("spinach", 1.0, "cup"), ("feta", 0.25, "cup"))),
    Recipe("Cottage cheese bowl", "breakfast", (("cottage cheese", 1.0, "cup"), ("blueberries", 0.5, "cup"), ("almonds", 0.25, "cup"))),
    Recipe("Grilled chicken salad", "lunch", (("chicken breast", 6.0, "oz"), ("mixed greens", 2.0, "cup"), ("tomato", 1.0, "ea"), ("olive oil", 1.0, "tbsp"))),
    Recipe("Tuna and white bean wrap", "lunch", (("tuna", 5.0, "oz"), ("white beans", 0.5, "cup"), ("whole wheat tortilla", 1.0, "ea"), ("lettuce", 1.0, "cup"))),
    Recipe("Turkey and quinoa bowl", "lunch", (("ground turkey", 5.0, "oz"), ("quinoa", 0.5, "cup"), ("bell pepper", 1.0, "ea"))),
    Recipe("Salmon with broccoli", "dinner", (("salmon", 6.0, "oz"), ("broccoli", 2.0, "cup"), ("lemon", 0.5, "ea"))),
    Recipe("Steak fajitas", "dinner", (("flank steak", 6.0, "oz"), ("bell pepper", 1.0, "ea"), ("onion", 0.5, "ea"), ("tortilla", 2.0, "ea"))),
    Recipe("Sheet pan chicken thighs", "dinner", (("chicken thighs", 8.0, "oz"), ("sweet potato", 1.0, "ea"), ("brussels sprouts", 1.0, "cup"))),
    Recipe("Shrimp stir fry", "dinner", (("shrimp", 6.0, "oz"), ("snap peas", 1.0, "cup"), ("brown rice", 0.5, "cup"))),
)

MEDITERRANEAN: tuple[Recipe, ...] = (
    Recipe("Olive oil toast with tomato", "breakfast", (("sourdough", 2.0, "slice"), ("tomato", 1.0, "ea"), ("olive oil", 1.0, "tbsp"))),
    Recipe("Greek yogurt with honey", "breakfast", (("greek yogurt", 1.0, "cup"), ("honey", 1.0, "tbsp"), ("walnuts", 0.25, "cup"))),
    Recipe("Shakshuka", "breakfast", (("eggs", 2.0, "ea"), ("tomato sauce", 0.75, "cup"), ("feta", 0.25, "cup"))),
    Recipe("Tabbouleh and chickpeas", "lunch", (("bulgur", 0.5, "cup"), ("parsley", 1.0, "cup"), ("tomato", 1.0, "ea"), ("chickpeas", 0.5, "cup"))),
    Recipe("Grilled veggie pita", "lunch", (("pita", 1.0, "ea"), ("zucchini", 0.5, "ea"), ("eggplant", 0.5, "ea"), ("hummus", 0.25, "cup"))),
    Recipe("Tuna and white bean salad", "lunch", (("tuna", 5.0, "oz"), ("white beans", 0.5, "cup"), ("red onion", 0.25, "ea"), ("olive oil", 1.0, "tbsp"))),
    Recipe("Baked branzino with lemon", "dinner", (("branzino", 8.0, "oz"), ("lemon", 1.0, "ea"), ("rosemary", 1.0, "tbsp"))),
    Recipe("Lamb kofta with tzatziki", "dinner", (("ground lamb", 6.0, "oz"), ("greek yogurt", 0.25, "cup"), ("cucumber", 0.5, "ea"))),
    Recipe("Chickpea stew", "dinner", (("chickpeas", 1.0, "cup"), ("tomato", 1.0, "ea"), ("spinach", 2.0, "cup"))),
    Recipe("Roasted eggplant pasta", "dinner", (("pasta", 2.0, "oz"), ("eggplant", 1.0, "ea"), ("tomato sauce", 0.5, "cup"))),
)

GLP1_FRIENDLY: tuple[Recipe, ...] = (
    Recipe("Bone broth and protein toast", "breakfast", (("bone broth", 1.0, "cup"), ("sourdough", 1.0, "slice"), ("turkey", 2.0, "oz"))),
    Recipe("Smoothie with collagen", "breakfast", (("almond milk", 1.0, "cup"), ("collagen powder", 1.0, "scoop"), ("frozen berries", 0.5, "cup"))),
    Recipe("Soft scrambled eggs", "breakfast", (("eggs", 2.0, "ea"), ("butter", 1.0, "tsp"), ("herbs", 1.0, "tsp"))),
    Recipe("Lentil soup", "lunch", (("lentils", 0.5, "cup"), ("carrot", 1.0, "ea"), ("celery", 1.0, "ea"), ("broth", 2.0, "cup"))),
    Recipe("Chicken and rice congee", "lunch", (("chicken breast", 4.0, "oz"), ("white rice", 0.25, "cup"), ("ginger", 1.0, "tsp"))),
    Recipe("Tuna salad on cucumber rounds", "lunch", (("tuna", 3.0, "oz"), ("cucumber", 1.0, "ea"), ("greek yogurt", 1.0, "tbsp"))),
    Recipe("Baked fish with mashed cauliflower", "dinner", (("white fish", 5.0, "oz"), ("cauliflower", 1.0, "cup"), ("butter", 1.0, "tsp"))),
    Recipe("Slow cooker chicken stew", "dinner", (("chicken thigh", 4.0, "oz"), ("carrot", 1.0, "ea"), ("potato", 1.0, "ea"), ("broth", 1.0, "cup"))),
    Recipe("Egg drop soup", "dinner", (("eggs", 2.0, "ea"), ("broth", 2.0, "cup"), ("scallion", 1.0, "ea"))),
    Recipe("Salmon and spinach", "dinner", (("salmon", 4.0, "oz"), ("spinach", 1.0, "cup"), ("lemon", 0.5, "ea"))),
)

VEGETARIAN: tuple[Recipe, ...] = (
    Recipe("Avocado toast", "breakfast", (("sourdough", 1.0, "slice"), ("avocado", 0.5, "ea"), ("everything seasoning", 1.0, "tsp"))),
    Recipe("Overnight oats", "breakfast", (("rolled oats", 0.5, "cup"), ("almond milk", 0.75, "cup"), ("chia", 1.0, "tbsp"))),
    Recipe("Veggie scramble", "breakfast", (("eggs", 2.0, "ea"), ("mushroom", 0.5, "cup"), ("spinach", 0.5, "cup"))),
    Recipe("Caprese sandwich", "lunch", (("ciabatta", 1.0, "ea"), ("mozzarella", 2.0, "oz"), ("tomato", 1.0, "ea"), ("basil", 0.25, "cup"))),
    Recipe("Lentil and feta bowl", "lunch", (("lentils", 0.5, "cup"), ("feta", 0.25, "cup"), ("cucumber", 0.5, "ea"))),
    Recipe("Black bean burrito", "lunch", (("black beans", 0.5, "cup"), ("rice", 0.25, "cup"), ("tortilla", 1.0, "ea"), ("salsa", 0.25, "cup"))),
    Recipe("Mushroom risotto", "dinner", (("arborio rice", 0.5, "cup"), ("mushroom", 1.0, "cup"), ("parmesan", 0.25, "cup"))),
    Recipe("Eggplant parmesan", "dinner", (("eggplant", 1.0, "ea"), ("tomato sauce", 1.0, "cup"), ("mozzarella", 2.0, "oz"))),
    Recipe("Chickpea curry", "dinner", (("chickpeas", 1.0, "cup"), ("coconut milk", 0.5, "cup"), ("spinach", 1.0, "cup"))),
    Recipe("Mac and cheese", "dinner", (("pasta", 2.0, "oz"), ("cheddar", 0.5, "cup"), ("milk", 0.25, "cup"))),
)

LOW_CARB: tuple[Recipe, ...] = (
    Recipe("Bacon and eggs", "breakfast", (("bacon", 2.0, "slice"), ("eggs", 2.0, "ea"))),
    Recipe("Cheese omelet", "breakfast", (("eggs", 3.0, "ea"), ("cheddar", 0.25, "cup"))),
    Recipe("Sausage and avocado", "breakfast", (("sausage", 2.0, "ea"), ("avocado", 0.5, "ea"))),
    Recipe("Chicken caesar (no croutons)", "lunch", (("chicken breast", 5.0, "oz"), ("romaine", 2.0, "cup"), ("parmesan", 0.25, "cup"))),
    Recipe("Cobb salad", "lunch", (("turkey", 3.0, "oz"), ("bacon", 1.0, "slice"), ("egg", 1.0, "ea"), ("blue cheese", 0.25, "cup"))),
    Recipe("Tuna lettuce wraps", "lunch", (("tuna", 5.0, "oz"), ("lettuce", 4.0, "leaf"), ("mayo", 1.0, "tbsp"))),
    Recipe("Steak and asparagus", "dinner", (("ribeye", 8.0, "oz"), ("asparagus", 1.0, "cup"))),
    Recipe("Pork chops with green beans", "dinner", (("pork chop", 6.0, "oz"), ("green beans", 1.0, "cup"))),
    Recipe("Salmon with cauliflower", "dinner", (("salmon", 6.0, "oz"), ("cauliflower", 1.0, "cup"))),
    Recipe("Burger lettuce wrap", "dinner", (("ground beef", 6.0, "oz"), ("cheddar", 1.0, "oz"), ("lettuce", 4.0, "leaf"))),
)

FAMILY_FRIENDLY: tuple[Recipe, ...] = (
    Recipe("Pancakes and bacon", "breakfast", (("pancake mix", 1.0, "cup"), ("milk", 1.0, "cup"), ("bacon", 4.0, "slice"))),
    Recipe("Cereal and fruit", "breakfast", (("cereal", 1.0, "cup"), ("milk", 1.0, "cup"), ("banana", 1.0, "ea"))),
    Recipe("French toast", "breakfast", (("bread", 4.0, "slice"), ("eggs", 2.0, "ea"), ("milk", 0.25, "cup"))),
    Recipe("Turkey sandwich", "lunch", (("bread", 2.0, "slice"), ("turkey", 4.0, "oz"), ("cheese", 1.0, "slice"))),
    Recipe("Mac and cheese", "lunch", (("pasta", 2.0, "oz"), ("cheddar", 0.5, "cup"), ("milk", 0.25, "cup"))),
    Recipe("Quesadilla", "lunch", (("tortilla", 2.0, "ea"), ("cheese", 0.5, "cup"))),
    Recipe("Spaghetti and meatballs", "dinner", (("spaghetti", 4.0, "oz"), ("meatballs", 6.0, "ea"), ("tomato sauce", 1.0, "cup"))),
    Recipe("Sheet pan chicken", "dinner", (("chicken thigh", 8.0, "oz"), ("potato", 2.0, "ea"), ("broccoli", 1.0, "cup"))),
    Recipe("Tacos", "dinner", (("ground beef", 8.0, "oz"), ("tortilla", 6.0, "ea"), ("cheese", 0.5, "cup"))),
    Recipe("Pizza night", "dinner", (("pizza dough", 1.0, "ea"), ("tomato sauce", 0.5, "cup"), ("mozzarella", 1.0, "cup"))),
)


DIETS: dict[str, tuple[Recipe, ...]] = {
    "high_protein": HIGH_PROTEIN,
    "mediterranean": MEDITERRANEAN,
    "glp1_friendly": GLP1_FRIENDLY,
    "vegetarian": VEGETARIAN,
    "low_carb": LOW_CARB,
    "family_friendly": FAMILY_FRIENDLY,
}


def by_course(diet: str) -> dict[str, list[Recipe]]:
    pool = DIETS[diet]
    out: dict[str, list[Recipe]] = {"breakfast": [], "lunch": [], "dinner": []}
    for r in pool:
        out.setdefault(r.course, []).append(r)
    return out
