import pandas as pd
from pathlib import Path

# Resolve project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Define paths safely
raw_path = BASE_DIR / "data" / "raw_execs.csv"
cleaned_path = BASE_DIR / "data" / "cleaned_execs.csv"

# Load raw CSV (tolerant parsing)
df = pd.read_csv(
    raw_path,
    encoding="utf-8",
    engine="python",
    on_bad_lines="skip"
)

# Normalize titles
df["Title"] = df["Title"].astype(str).str.strip()

# Senior exec keywords
senior_keywords = [
    "Chief",
    "CMO",
    "CEO",
    "CTO",
    "CFO",
    "COO",
    "President",
    "Vice President",
    "VP",
    "Founder"
]

def is_senior(title):
    title = title.lower()
    return any(k.lower() in title for k in senior_keywords)

# Filter
clean_df = df[df["Title"].apply(is_senior)]

# Ensure output directory exists
cleaned_path.parent.mkdir(parents=True, exist_ok=True)

# Save cleaned CSV
clean_df.to_csv(cleaned_path, index=False)

print(f"Senior executives retained: {len(clean_df)}")
print(f"Saved to: {cleaned_path}")


#2  Assign seniority score (lower = more senior)
def seniority_score(title):
    title = title.lower()
    if "ceo" in title or "founder" in title:
        return 1
    if "chief" in title:
        return 2
    if "president" in title or "coo" in title:
        return 3
    if "vice president" in title or "vp" in title:
        return 4
    return 5

clean_df["seniority_score"] = clean_df["Title"].apply(seniority_score)

# Sort by seniority
clean_df = clean_df.sort_values("seniority_score")

# Select top 50 executives
final_df = clean_df.head(50)

# Save final list
final_df.to_csv(cleaned_path, index=False)

print(f"Final executives selected: {len(final_df)}")
print(f"Saved to: {cleaned_path}")
