import joblib
import pandas as pd
from sklearn.model_selection import train_test_split

# Charger le modèle Random Forest
m = joblib.load("models/model.pkl")

# Charger le jeu de données
df = pd.read_csv("data/transactions.csv")

# Séparer les variables explicatives et la cible
X = df.drop(columns=["fraude"])
y = df["fraude"]

# Séparer les données en entraînement et test
Xtr, Xte, ytr, yte = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

# Créer un cas individuel à expliquer
CAS = pd.DataFrame([{
    "montant": 1800.0,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}])

