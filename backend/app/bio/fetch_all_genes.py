import time
import json
from app.bio.ncbi_fetch import fetch_gene_summary

genes = [
    "APOE",
    "APP",
    "PSEN1",
    "SNCA",
    "LRRK2",
    "PINK1",
    "SOD1",
    "C9orf72",
    "FUS",
    "HTT",
]

results = {}

for symbol in genes:
    print(f"Fetching {symbol}...")
    data = fetch_gene_summary(symbol)
    results[symbol] = data
    time.sleep(0.4)

with open("gene_data_pull.json", "w") as f:
    json.dump(results, f, indent=2)

print("\nDone. Saved to gene_data_pull.json")
