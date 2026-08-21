from Bio import Entrez
import json

Entrez.email = "shruty1522@gmail.com"
Entrez.api_key = None

summary_handle = Entrez.esummary(db="gene", id="3064", version="2.0")
summary_data = Entrez.read(summary_handle)
summary_handle.close()
doc = summary_data["DocumentSummarySet"]["DocumentSummary"][0]

corrected = {
    "gene_symbol": "HTT",
    "official_full_name": doc.get("Name", ""),
    "description": doc.get("Description", ""),
    "chromosome": doc.get("Chromosome", ""),
    "map_location": doc.get("MapLocation", ""),
    "summary": doc.get("Summary", ""),
    "ncbi_gene_id": "3064",
    "ncbi_url": "https://www.ncbi.nlm.nih.gov/gene/3064",
    "status": "success"
}

with open("gene_data_pull.json") as f:
    data = json.load(f)
data["HTT"] = corrected
with open("gene_data_pull.json", "w") as f:
    json.dump(data, f, indent=2)

print("Fixed HTT:", corrected["official_full_name"], "| chr", corrected["chromosome"])
