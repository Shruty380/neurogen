import json

with open("gene_data_pull.json") as f:
    ncbi_data = json.load(f)

gene_meta = {
    "APOE4":   {"search": "APOE",    "risk": "High",   "disease": "alzheimers"},
    "APP":     {"search": "APP",     "risk": "High",   "disease": "alzheimers"},
    "PSEN1":   {"search": "PSEN1",   "risk": "High",   "disease": "alzheimers"},
    "SNCA":    {"search": "SNCA",    "risk": "High",   "disease": "parkinsons"},
    "LRRK2":   {"search": "LRRK2",   "risk": "High",   "disease": "parkinsons"},
    "PINK1":   {"search": "PINK1",   "risk": "Medium", "disease": "parkinsons"},
    "SOD1":    {"search": "SOD1",    "risk": "High",   "disease": "als"},
    "C9orf72": {"search": "C9orf72", "risk": "High",   "disease": "als"},
    "FUS":     {"search": "FUS",     "risk": "Medium", "disease": "als"},
    "HTT":     {"search": "HTT",     "risk": "High",   "disease": "huntingtons"},
}

print("    db.add_all([")
for display_symbol, meta in gene_meta.items():
    ncbi = ncbi_data[meta["search"]]
    full_name = (ncbi.get("official_full_name") or display_symbol).replace('"', "'")
    role = ncbi.get("summary", "").replace('"', "'").strip()
    chromosome = ncbi.get("chromosome", "")
    source = ncbi.get("ncbi_url", "")
    disease_var = meta["disease"]
    print(f'        models.Gene(symbol="{display_symbol}", full_name="{full_name}", chromosome="{chromosome}", role="{role}", risk_level="{meta["risk"]}", source="{source}", disease_id={disease_var}.id),')
print("    ])")
