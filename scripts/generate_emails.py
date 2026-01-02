import pandas as pd
from pathlib import Path
import re

# Resolve project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Paths
input_path = BASE_DIR / "data" / "cleaned_execs.csv"
output_path = BASE_DIR / "final_exec_emails.csv"

# Load the final 50 executives
df = pd.read_csv(input_path)

# Known exceptions (only where brand ≠ domain)
KNOWN_DOMAINS = {
    "Google Cloud": "google.com",
    "Heroku (Salesforce)": "salesforce.com",
    "IBM Storage Systems": "ibm.com",
    "Adobe Enterprise": "adobe.com",
    "Redis Labs": "redis.com",
    "VMware": "vmware.com"
}

def infer_domain(company):
    if company in KNOWN_DOMAINS:
        return KNOWN_DOMAINS[company]

    c = company.lower().strip()
    c = re.sub(r"\(.*?\)", "", c)  # remove bracket text
    c = re.sub(r"\b(inc|ltd|llc|corp|corporation|company|networks|labs)\b", "", c)
    c = re.sub(r"[^a-z0-9\.]", "", c)

    if "." in c:
        return c

    return f"{c}.com"

emails_1, emails_2, domains, notes = [], [], [], []

for _, row in df.iterrows():
    name = str(row["Name"]).lower().strip()
    company = str(row["Company"]).strip()

    # Handle missing name explicitly
    if name in ["—", ""]:
        domains.append(infer_domain(company))
        emails_1.append("")
        emails_2.append("")
        notes.append("missing_name_in_source")
        continue

    # Remove nicknames / annotations like (JJ)
    name = re.sub(r"\(.*?\)", "", name).strip()

    parts = name.split()
    first = parts[0]
    last = parts[-1]

    domain = infer_domain(company)

    emails_1.append(f"{first}.{last}@{domain}")
    emails_2.append(f"{first[0]}{last}@{domain}")
    domains.append(domain)
    notes.append("")

df["Email_Domain"] = domains
df["Email_1"] = emails_1
df["Email_2"] = emails_2
df["email_note"] = notes

# Save final file
df.to_csv(output_path, index=False)

print("✅ Final email list generated (clean & automated)")
print(f"📄 Saved to: {output_path}")
