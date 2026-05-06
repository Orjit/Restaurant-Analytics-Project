import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns


BASE_DIR = r"D:\project"

RAW_PATH = os.path.join(BASE_DIR, "data", "raw", "Dataset.xlsx")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs", "charts")

CLEANED_FILE = os.path.join(PROCESSED_DIR, "cleaned_data.csv")


os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


print("Loading data...")

if not os.path.exists(RAW_PATH):
    raise FileNotFoundError(f"File not found: {RAW_PATH}")

df = pd.read_excel(RAW_PATH, engine="openpyxl")

print("Data loaded successfully")

print("Cleaning data...")

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df = df.drop_duplicates()
df = df.fillna({
    "cuisines": "Unknown",
    "city": "Unknown",
    "aggregate_rating": 0,
    "price_range": 0,
    "has_online_delivery": "No"
})

df.to_csv(CLEANED_FILE, index=False)
print(f"Cleaned data saved → {CLEANED_FILE}")
print("\nRunning analysis...\n")
print("Top Cuisines:")
cuisine_counts = df['cuisines'].astype(str).str.split(',').explode().str.strip().value_counts()

top3 = cuisine_counts.head(3)
percentage = (top3 / len(df)) * 100

print(top3)
print("\nPercentage:")
print(percentage)
print("\nCity Analysis:")

top_city = df['city'].value_counts().idxmax()
avg_rating_city = df.groupby('city')['aggregate_rating'].mean()
best_city = avg_rating_city.idxmax()

print("City with most restaurants:", top_city)
print("City with best ratings:", best_city)
print("\nGenerating Price Distribution Chart...")

plt.figure()
sns.countplot(x='price_range', data=df)
plt.title("Price Range Distribution")
plt.savefig(os.path.join(OUTPUT_DIR, "price_distribution.png"))
plt.close()
print("\nOnline Delivery Analysis:")

online_pct = df['has_online_delivery'].value_counts(normalize=True) * 100
rating_comparison = df.groupby('has_online_delivery')['aggregate_rating'].mean()

print("Online Delivery %:")
print(online_pct)

print("\nRating Comparison:")
print(rating_comparison)
summary_path = os.path.join(PROCESSED_DIR, "summary.txt")

with open(summary_path, "w") as f:
    f.write("=== ANALYSIS SUMMARY ===\n\n")
    f.write("Top 3 Cuisines:\n")
    f.write(str(top3) + "\n\n")
    f.write("Cuisine Percentage:\n")
    f.write(str(percentage) + "\n\n")
    f.write(f"Top City: {top_city}\n")
    f.write(f"Best Rated City: {best_city}\n\n")
    f.write("Online Delivery %:\n")
    f.write(str(online_pct) + "\n\n")
    f.write("Rating Comparison:\n")
    f.write(str(rating_comparison) + "\n")

print(f"\nSummary saved → {summary_path}")

print("\nPIPELINE COMPLETED SUCCESSFULLY")