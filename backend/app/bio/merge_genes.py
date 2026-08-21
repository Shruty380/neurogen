path = "seed_data.py"
with open(path) as f:
    content = f.read()

old = '''    db.add_all([
        models.Gene(symbol="APOE4", full_name="Apolipoprotein E4", chromosome="19", role="Major genetic risk factor. Impairs amyloid-beta clearance and promotes plaque formation.", risk_level="High", disease_id=alzheimers.id),
        models.Gene(symbol="APP", full_name="Amyloid Precursor Protein", chromosome="21", role="Mutations cause overproduction of amyloid-beta peptides leading to early-onset Alzheimer's.", risk_level="High", disease_id=alzheimers.id),
        models.Gene(symbol="PSEN1", full_name="Presenilin 1", chromosome="14", role="Most common cause of familial early-onset Alzheimer's. Affects gamma-secretase processing of APP.", risk_level="High", disease_id=alzheimers.id),
        models.Gene(symbol="SNCA", full_name="Alpha-Synuclein", chromosome="4", role="Mutations lead to toxic protein aggregation and Lewy body formation.", risk_level="High", disease_id=parkinsons.id),
        models.Gene(symbol="LRRK2", full_name="Leucine Rich Repeat Kinase 2", chromosome="12", role="Most common genetic cause of familial Parkinson's. Mutations increase kinase activity causing neuronal death.", risk_level="High", disease_id=parkinsons.id),
        models.Gene(symbol="PINK1", full_name="PTEN-induced Kinase 1", chromosome="1", role="Regulates mitochondrial quality control. Loss of function impairs mitophagy.", risk_level="Medium", disease_id=parkinsons.id),
        models.Gene(symbol="SOD1", full_name="Superoxide Dismutase 1", chromosome="21", role="First ALS gene discovered. Mutations cause toxic free radical generation in motor neurons.", risk_level="High", disease_id=als.id),
        models.Gene(symbol="C9orf72", full_name="Chromosome 9 Open Reading Frame 72", chromosome="9", role="Most common genetic cause of ALS. GGGGCC repeat expansion causes RNA toxicity.", risk_level="High", disease_id=als.id),
        models.Gene(symbol="FUS", full_name="Fused in Sarcoma", chromosome="16", role="RNA-binding protein mutations cause cytoplasmic mislocalization and toxic aggregation.", risk_level="Medium", disease_id=als.id),
        models.Gene(symbol="HTT", full_name="Huntingtin", chromosome="4", role="CAG repeat expansion beyond 36 repeats produces mutant huntingtin protein. Longer repeats mean earlier onset.", risk_level="High", disease_id=huntingtons.id),
    ])'''

with open("gene_code_block.txt") as f:
    new = f.read().strip()

if old not in content:
    print("OLD BLOCK NOT FOUND — nothing changed. Send this to Claude.")
else:
    content = content.replace(old, new)
    with open(path, "w") as f:
        f.write(content)
    print("seed_data.py updated successfully with real NCBI gene data.")
