import pandas as pd

# 1. Dataset ko load karein (Apne path ke mutabiq change kar sakte hain)
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

# 2. Cuisines column se khali (null) values ko hatayein
df_cuisines = df['Cuisines'].dropna()

# 3. Ek restaurant mein multiple cuisines ho sakti hain (comma separated), unhe alag karein
all_cuisines = df_cuisines.str.split(', ').explode()

# 4. Top 3 sabse common cuisines nikalein
top_3_cuisines = all_cuisines.value_counts().head(3)
total_restaurants = len(df)

print("============ LEVEL 1 - TASK 1: TOP CUISINES ============")
# 5. Loop chalakar result aur percentage print karein
for cuisine, count in top_3_cuisines.items():
    percentage = (count / total_restaurants) * 100
    print(f"Cuisine: {cuisine:<12} | Count: {count:<5} | Percentage: {percentage:.2f}%")
print("========================================================")