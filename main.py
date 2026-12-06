#!/usr/bin/env python3
"""Soto Ayam Lamongan for make.fun One Perfect Dish: The Indonesian Recipe."""
import os

RECIPE = """Soto Ayam Lamongan - turmeric chicken soup with crunchy koya.
Serves 4. Lemongrass and fried garlic scent the golden broth; koya melts in, making each spoonful nutty and savoury.
Ingredients: 600g chicken thighs, 2L water, 3 lemongrass stalks, 4cm galangal, 3 salam leaves, 2 tsp turmeric, 6 garlic cloves, 4 shallots, 2 tsp coriander, 1 tsp white pepper, 100g rice vermicelli, 100g bean sprouts, 2 boiled eggs, 2 spring onions, 1 lime, 50g koya (pounded shrimp crackers and fried garlic).
1. Blend garlic, shallots, turmeric, coriander and pepper with 3 tbsp water. Fry in 2 tbsp oil on medium heat 3 minutes until dark gold and fragrant.
2. Add chicken, water, lemongrass, galangal and salam. Simmer 35 minutes until the chicken shreds easily; lift out and shred, keeping the broth simmering.
3. Cook vermicelli 3 minutes, drain. Halve eggs, slice spring onions.
4. Ladle broth over vermicelli, chicken, sprouts and egg. Top with koya, spring onion, fried shallots, lime, and sambal to taste."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
