class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients
        self.instructions = instructions

    def display(self):
        print(f"\nDish ID: {self.dish_id}")
        print(f"Dish Name: {self.dish_name}")
        print(f"Ingredients: {', '.join(self.ingredients)}")
        print(f"Instructions: {self.instructions}")


class Cookbook:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)

    def show_all_dishes(self):
        if not self.dishes:
            print("No dishes in cookbook.")
        for dish in self.dishes:
            dish.display()

cookbook = Cookbook()

d1 = Dish(1, "Pasta", ["noodles", "salt", "sauce"], "Boil and mix ingredients.")
d2 = Dish(2, "Tea", ["tea leaves", "milk", "sugar"], "Boil water and mix all ingredients.")

cookbook.add_dish(d1)
cookbook.add_dish(d2)

cookbook.show_all_dishes()