import pandas as pd
import ast

def load_data():
    df = pd.read_csv('data/recipes.csv', encoding='latin-1')
    df['ingredients'] = df['ingredients'].apply(lambda x: ast.literal_eval(x) if pd.notna(x) else [])
    df['ingredient_count'] = df['ingredients'].apply(len)
    return df

def find_recipes(max_time=30, max_ingredients=10, diet=None):
    df = load_data()
    
    filtered = df[df['cooking_time_minutes'] <= max_time]
    
    filtered = filtered[filtered['ingredient_count'] <= max_ingredients]
    
    if diet:
        filtered = filtered[filtered['dietary_restrictions'].str.contains(diet, case=False, na=False)]
    
    filtered = filtered.sort_values('ingredient_count')
    
    return filtered

def show_recipes(recipes, limit=5):
    if len(recipes) == 0:
        print("No recipes found with those filters :(")
        return
    
    print(f"\nFound {len(recipes)} recipes. Showing top {limit}:\n")
    
    for idx, row in recipes.head(limit).iterrows():
        print(f"--- {row['recipe_name']} ({row['cuisine']}) ---")
        print(f"  Time: {row['cooking_time_minutes']} mins")
        print(f"  Ingredients ({row['ingredient_count']}): {', '.join(row['ingredients'][:5])}{'...' if row['ingredient_count'] > 5 else ''}")
        print(f"  Calories: {row['calories_per_serving']}/serving")
        print()

if __name__ == "__main__":
    print("===== BROKE STUDENT MEALS =====")
    print("Finding quick & simple recipes...\n")
    
    recipes = find_recipes(max_time=20, max_ingredients=8)
    show_recipes(recipes)
    
    print("\n--- VEGETARIAN OPTIONS ---")
    veg_recipes = find_recipes(max_time=30, max_ingredients=10, diet='vegetarian')
    show_recipes(veg_recipes, limit=3)