import pandas as pd
import shap

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from xai_commun import m, Xte

# Sélectionner 400 transactions
Xs = Xte.sample(400, random_state=0)

# Calculer les valeurs SHAP
sv = shap.TreeExplainer(m)(Xs)[:, :, 1]

# Importance globale : moyenne des valeurs SHAP absolues
imp = pd.Series(
    abs(sv.values).mean(0),
    index=Xs.columns
)

print("Importance globale SHAP :")
print(imp.sort_values(ascending=False).round(4).to_string())

# Graphique global
shap.plots.beeswarm(sv, show=False)

plt.tight_layout()
plt.savefig("reports/shap_global.png", dpi=120)
plt.close("all")

# Dépendance entre montant et contribution SHAP
plt.scatter(
    Xs["montant"],
    sv[:, "montant"].values,
    c=Xs["nuit"],
    cmap="coolwarm",
    s=12
)

plt.xscale("log")
plt.xlabel("Montant (MAD)")
plt.ylabel("Contribution SHAP du montant")
plt.colorbar(label="Nuit")

plt.tight_layout()
plt.savefig("reports/shap_montant.png", dpi=120)
plt.close()

print("Graphiques ecrits")
