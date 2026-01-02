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
