import pandas as pd

# 1. Dataset ko load karein
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

print("============ LEVEL 2 - TASK 4: RESTAURANT CHAINS ============")

# 2. Restaurant chains ko dhoodhna (jinka naam ek se zyada baar aaya ho)
name_counts = df['Restaurant Name'].value_counts()
chains = name_counts[name_counts > 1]

print(f"1. Total unique restaurant names: {df['Restaurant Name'].nunique()}")
print(f"2. Number of restaurant chains identified (appearing > 1 time): {len(chains)}")

# 3. Chains ki ratings aur popularity (Votes) ka analysis karna
chain_analysis = df.groupby('Restaurant Name').agg(
    Outlets=('Restaurant Name', 'count'),
    Avg_Rating=('Aggregate rating', 'mean'),
    Total_Votes=('Votes', 'sum')
).loc[chains.index]

# 4. Top 5 chains outlets ke hisab se dikhana
print("\n3. Top 5 Restaurant Chains by Number of Outlets:")
for name, row in chain_analysis.head(5).iterrows():
    print(f"   - {name:<20} | Outlets: {int(row['Outlets']):<3} | Avg Rating: {row['Avg_Rating']:.2f} | Total Votes: {int(row['Total_Votes'])}")

# 5. Top 5 highest rated chains dikhana (kam se kam 4 outlets wali chains taaki data generalized ho)
print("\n4. Top 5 Highest Rated & Popular Chains (Min 4 outlets):")
top_rated_chains = chain_analysis[chain_analysis['Outlets'] >= 4].sort_values(by='Avg_Rating', ascending=False).head(5)
for name, row in top_rated_chains.iterrows():
    print(f"   - {name:<25} | Outlets: {int(row['Outlets']):<2} | Avg Rating: {row['Avg_Rating']:.2f} | Total Votes: {int(row['Total_Votes'])}")

print("=============================================================")