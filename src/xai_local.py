import shap

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from xai_commun import m, CAS

# Créer l'explicateur SHAP pour le modèle Random Forest
ex = shap.TreeExplainer(m)

# Extraire l'explication de la classe 1 (fraude)
e = ex(CAS)[0, :, 1]

# Afficher la valeur de base
print("Moyenne du modele :", round(e.base_values, 4))

# Afficher les contributions des variables
for nom, c in sorted(
    zip(CAS.columns, e.values),
    key=lambda t: -abs(t[1])
):
    print(f"{nom:11s} {c:+.4f}")

# Vérifier la propriété d'additivité
print("Somme :", round(e.base_values + e.values.sum(), 4))

print(
    "Prediction :",
    round(m.predict_proba(CAS)[0, 1], 4)
)

# Générer le graphique SHAP Waterfall
shap.plots.waterfall(e, show=False)

plt.tight_layout()
plt.savefig("reports/shap_benali.png", dpi=120)
plt.close()
