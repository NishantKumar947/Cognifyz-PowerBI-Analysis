import pandas as pd

# 1. Dataset ko load karein
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

print("============ LEVEL 2 - TASK 2: CUISINE COMBINATION ============")

# 2. Khali (null) cuisines values ko hatayein
df_cleaned = df.dropna(subset=['Cuisines'])

# 3. Cuisine combinations ka count aur unki average rating group karke nikaalna
combo_analysis = df_cleaned.groupby('Cuisines').agg(
    Count=('Aggregate rating', 'count'),
    Average_Rating=('Aggregate rating', 'mean')
)

# 4. Sabse common cuisine combinations (Top 5) ko display karna
print("1. Top 5 Most Common Cuisine Combinations:")
top_common = combo_analysis.sort_values(by='Count', ascending=False).head(5)
for cuisine, row in top_common.iterrows():
    print(f"   - Combination: {cuisine:<30} | Restaurants: {int(row['Count']):<4} | Avg Rating: {row['Average_Rating']:.2f}")

# 5. Ye dekhna ki kya kuch combinations ki rating zyada hoti hai
# (Ham un combinations ko dekhenge jo kam se kam 10 restaurants mein hain taaki data reliable rahe)
print("\n2. Cuisine Combinations that tend to have Higher Ratings (Min 10 restaurants):")
higher_rated = combo_analysis[combo_analysis['Count'] >= 10].sort_values(by='Average_Rating', ascending=False).head(5)
for cuisine, row in higher_rated.iterrows():
    print(f"   - Combination: {cuisine:<30} | Restaurants: {int(row['Count']):<4} | Avg Rating: {row['Average_Rating']:.2f}")

print("===============================================================")