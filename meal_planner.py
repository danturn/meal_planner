#!/usr/bin/env python3
"""
Meal planner that generates a weekly menu based on historical meal data.
Usage: python meal_planner.py [path_to_csv] [--no-curry]
"""

import csv
import random
import sys

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Day preferences based on historical patterns
DAY_PREFERENCES = {
    "Monday": ["lighter", "quick", "chicken", "stew"],
    "Tuesday": ["soup", "fish", "stew", "quick", "mezze"],
    "Wednesday": ["curry", "mexican", "asian"],
    "Thursday": ["pasta", "quick"],
    "Friday": ["treat"],
    "Saturday": ["mezze", "fish", "meat", "comfort"],
    "Sunday": ["roast", "comfort", "pasta"],
}


def load_meals_from_csv(filepath):
    """Load meals from CSV, returning dict of {name: category}."""
    meals = {}
    with open(filepath, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row.get("Name", "").strip()
            category = row.get("Category", "").strip().lower()
            if name and category:
                meals[name] = category
    return meals


def generate_menu(meals, exclude_categories=None):
    """Generate a weekly menu based on day preferences."""
    exclude_categories = exclude_categories or []
    menu = {}
    used_meals = set()

    for day in DAYS:
        preferences = DAY_PREFERENCES[day]

        # Get meals matching this day's preferred categories
        candidates = [
            name for name, cat in meals.items()
            if cat in preferences
            and name not in used_meals
            and cat not in exclude_categories
        ]

        # If no candidates, pick from any remaining meals
        if not candidates:
            candidates = [
                name for name, cat in meals.items()
                if name not in used_meals
                and cat not in exclude_categories
            ]

        if candidates:
            meal = random.choice(candidates)
            menu[day] = meal
            used_meals.add(meal)
        else:
            menu[day] = "No meal available"

    return menu


def print_menu(menu):
    """Print the menu."""
    for day in DAYS:
        print(f"**{day}:** {menu[day]}")


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else "meals.csv"

    exclude = []
    if "--no-curry" in sys.argv:
        exclude.append("curry")

    meals = load_meals_from_csv(csv_path)
    menu = generate_menu(meals, exclude_categories=exclude)
    print_menu(menu)


if __name__ == "__main__":
    main()
