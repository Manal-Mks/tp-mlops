import numpy as np
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

from xai_commun import m, X, Xtr, Xte, ytr, yte, CAS

# Transformation logarithmique du montant
def logm(d):
    d = d.copy()
    d["log_montant"] = np.log10(d.pop("montant"))
    return d

# Comparer les deux régressions logistiques
for nom, f in [
    ("montant brut", lambda d: d),
    ("log(montant)", logm)
]:

    lr = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ).fit(f(Xtr), ytr)

    print(
        f"logistique, {nom:12s} F1 = "
        f"{f1_score(yte, lr.predict(f(Xte))):.4f}"
    )

    coef = pd.Series(
        lr[-1].coef_[0],
        index=f(Xtr).columns
    )

    print(
        "Coefficients standardises :",
        coef.round(2).to_dict()
    )

    brut = np.exp(coef / lr[0].scale_)

    if nom == "log(montant)":
        print(
            "Cote x",
            round(brut["anciennete"], 3),
            "par mois d'anciennete ; x",
            round(brut["freq_24h"], 2),
            "par transaction en 24 h"
        )

# Comparer plusieurs profondeurs d'arbres
for profondeur in [2, 3, 4, 6, None]:

    t = DecisionTreeClassifier(
        max_depth=profondeur,
        random_state=0
    ).fit(Xtr, ytr)

    print(
        f"Arbre profondeur {str(profondeur):4s} : "
        f"{t.get_n_leaves():3d} feuilles, "
        f"F1 = {f1_score(yte, t.predict(Xte)):.4f}"
    )

# Afficher l'arbre de profondeur 3
t3 = DecisionTreeClassifier(
    max_depth=3,
    random_state=0
).fit(Xtr, ytr)

print(export_text(
    t3,
    feature_names=list(X.columns),
    decimals=1
))

print(
    "Mme Benali : feuille",
    t3.apply(CAS)[0],
    "| P =",
    round(t3.predict_proba(CAS)[0, 1], 3)
)

print(
    "Foret : F1 =",
    round(f1_score(yte, m.predict(Xte)), 4)
)
