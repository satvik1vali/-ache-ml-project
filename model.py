import pandas as pd
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

df = pd.read_csv("labeled_data.csv")

def smiles_to_fingerprint(smiles):
    try:
        if not isinstance(smiles, str):
            return None
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return None
        fp = AllChem.GetMorganFingerprintAsBitVect(mol, 2, nBits=1024)
        return list(fp)
    except:
        return None

df['fingerprint'] = df['smiles'].apply(smiles_to_fingerprint)
df = df.dropna(subset=['fingerprint'])

print(f"Valid compounds: {len(df)}")
df.to_csv("fingerprint_data.csv", index=False)
print("Done. fingerprint_data.csv created.")
