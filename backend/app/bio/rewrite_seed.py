import json

with open("gene_data_pull.json") as f:
    ncbi = json.load(f)

gene_meta = [
    ("APOE4",   "APOE",    "High",   "a"),
    ("APP",     "APP",     "High",   "a"),
    ("PSEN1",   "PSEN1",   "High",   "a"),
    ("SNCA",    "SNCA",    "High",   "p"),
    ("LRRK2",   "LRRK2",   "High",   "p"),
    ("PINK1",   "PINK1",   "Medium", "p"),
    ("SOD1",    "SOD1",    "High",   "s"),
    ("C9orf72", "C9orf72", "High",   "s"),
    ("FUS",     "FUS",     "Medium", "s"),
    ("HTT",     "HTT",     "High",   "h"),
]

gene_lines = []
for display, lookup, risk, disease_var in gene_meta:
    d = ncbi[lookup]
    full_name = (d.get("official_full_name") or display).replace('"', "'")
    role = d.get("summary", "").replace('"', "'").strip()
    chromosome = d.get("chromosome", "")
    source = d.get("ncbi_url", "")
    gene_lines.append(
        f'        models.Gene(symbol="{display}", full_name="{full_name}", chromosome="{chromosome}", role="{role}", risk_level="{risk}", source="{source}", disease_id={disease_var}.id),'
    )
gene_block = "    db.add_all([\n" + "\n".join(gene_lines) + "\n    ])"

content = '''from app.database import SessionLocal, engine, Base
from app import models

Base.metadata.create_all(bind=engine)

def seed():
    db = SessionLocal()
    db.query(models.Biomarker).delete()
    db.query(models.Gene).delete()
    db.query(models.Disease).delete()
    a = models.Disease(name="Alzheimer's Disease", category="Neurodegenerative", description="Progressive memory loss from amyloid plaques and tau tangles.", affected_region="Hippocampus, Cortex", prevalence="55 million worldwide", onset_age="65+")
    p = models.Disease(name="Parkinson's Disease", category="Neurodegenerative", description="Loss of dopaminergic neurons causing motor dysfunction.", affected_region="Substantia Nigra", prevalence="10 million worldwide", onset_age="60+")
    s = models.Disease(name="ALS", category="Motor Neuron Disease", description="Progressive motor neuron degeneration causing paralysis.", affected_region="Motor Cortex, Spinal Cord", prevalence="300,000 worldwide", onset_age="40-70")
    h = models.Disease(name="Huntington's Disease", category="Neurodegenerative", description="CAG repeat expansion destroys striatal neurons.", affected_region="Striatum, Cortex", prevalence="30,000 in USA", onset_age="30-50")
    db.add_all([a, p, s, h])
    db.commit()
    db.refresh(a)
    db.refresh(p)
    db.refresh(s)
    db.refresh(h)
''' + gene_block + '''
    db.add_all([
        models.Biomarker(name="Amyloid-beta 42", type="Protein", sample_source="CSF", clinical_significance="Reduced levels indicate plaque accumulation", disease_id=a.id),
        models.Biomarker(name="Alpha-synuclein", type="Protein", sample_source="CSF", clinical_significance="Aggregated forms indicate Lewy body pathology", disease_id=p.id),
        models.Biomarker(name="Neurofilament Light Chain", type="Protein", sample_source="Blood", clinical_significance="Elevated NfL reflects motor neuron damage", disease_id=s.id),
        models.Biomarker(name="Mutant Huntingtin", type="Protein", sample_source="CSF", clinical_significance="Tracks disease burden", disease_id=h.id),
    ])
    db.commit()
    db.close()
    print("Done: 4 diseases, 10 genes, 4 biomarkers seeded")

if __name__ == "__main__":
    seed()
'''

with open("seed_data.py", "w") as f:
    f.write(content)

print("seed_data.py rewritten with all 10 real NCBI genes.")
