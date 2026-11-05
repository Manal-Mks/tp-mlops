import pandas as pd
from sklearn.inspection import permutation_importance

from xai_commun import m, X, Xte, yte, CAS

# Prédiction pour le cas de Mme Benali
prediction = m.predict_proba(CAS)[0, 1]

print("P(fraude) Mme Benali :", round(prediction, 4))

# Calcul de l'importance par permutation
r = permutation_importance(
    m,
    Xte,
    yte,
    scoring="f1",
    n_repeats=10,
    random_state=0
)

# Comparaison des deux méthodes
t = pd.DataFrame({
    "MDI (foret)": m.feature_importances_,
    "permutation": r.importances_mean,
    "ecart-type": r.importances_std
}, index=X.columns).round(3)

print("\nImportance des variables :")
print(t.sort_values(
    "permutation",
    ascending=False
).to_string())
