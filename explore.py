import pandas as pd

df = pd.read_csv('data/recipes.csv', encoding='latin-1')

print("===== DATASET INFO =====")
print(f"Total recipes: {len(df)}")
print(f"Columns: {list(df.columns)}")
print()

print("===== FIRST 5 RECIPES =====")
print(df.head())
print()

print("===== COOKING TIME STATS =====")
print(f"Fastest: {df['cooking_time_minutes'].min()} mins")
print(f"Slowest: {df['cooking_time_minutes'].max()} mins")
print(f"Average: {df['cooking_time_minutes'].mean():.1f} mins")
print()

print("===== QUICK RECIPES (<=30 mins) =====")
quick = df[df['cooking_time_minutes'] <= 30]
print(f"Found {len(quick)} quick recipes")
print(quick[['recipe_name', 'cooking_time_minutes', 'cuisine']].head(10))