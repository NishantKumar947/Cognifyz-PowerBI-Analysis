import pandas as pd

# 1. Dataset ko load karein
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

print("============ LEVEL 1 - TASK 2: CITY ANALYSIS ============")

# 2. Shahar (City) wise restaurants ka count nikaalna
city_counts = df['City'].value_counts()
highest_rest_city = city_counts.idxmax()
highest_rest_count = city_counts.max()

print(f"1. City with the highest number of restaurants: {highest_rest_city} ({highest_rest_count} restaurants)")

# 3. Har shahar ke liye average rating calculate karna
city_avg_rating = df.groupby('City')['Aggregate rating'].mean()

print("\n2. Top 5 Cities with their Average Ratings:")
# Kuch top shahron ki average rating display karte hain
for city, avg_rate in city_avg_rating.loc[city_counts.head().index].items():
    print(f"   - {city:<12}: {avg_rate:.2f}")

# 4. Wo shahar dhundna jiski average rating sabse zyada hai
highest_rating_city = city_avg_rating.idxmax()
highest_rating_val = city_avg_rating.max()

print(f"\n3. City with the highest average rating: {highest_rating_city} ({highest_rating_val:.2f} rating)")
print("=========================================================")