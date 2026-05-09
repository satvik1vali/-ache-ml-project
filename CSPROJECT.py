import csv

def clean_row(row, header):
    mol_idx = header.index("molecule_chembl_id")
    smiles_idx = header.index("canonical_smiles")
    val_idx = header.index("standard_value")
    return {
        "molecule_id": row[mol_idx],
        "smiles": row[smiles_idx],
        "standard_value": row[val_idx]
    }

with open("acetylcholinesterase_01_bioactivity_data_raw.csv", "r") as infile, \
     open("cleaned_data.csv", "w", newline="") as outfile:
    
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    
    header = next(reader)
    writer.writerow(["molecule_id", "smiles", "standard_value"])
    
    for row in reader:
        cleaned = clean_row(row, header)
        if cleaned["standard_value"] != "":
            writer.writerow([cleaned["molecule_id"], cleaned["smiles"], cleaned["standard_value"]])

print("Done. cleaned_data.csv created.")