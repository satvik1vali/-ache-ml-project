import pickle
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

smiles = input("Enter SMILES string: ")

mol = Chem.MolFromSmiles(smiles)
if mol is None:
    print("Invalid SMILES string")
else:
    fp = AllChem.GetMorganFingerprintAsBitVect(mol, 2, nBits=1024)
    X = np.array(list(fp)).reshape(1, -1)
    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0][1]
    
    result = "ACTIVE" if prediction == 1 else "INACTIVE"
    print(f"Prediction: {result}")
    print(f"Probability of being active: {probability:.2%}")
