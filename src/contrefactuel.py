import numpy as np

from xai_commun import m, CAS

# Fonction qui retourne la probabilité de fraude
def p(d):
    return m.predict_proba(d)[0, 1]

# Situation réelle
print("Situation reelle : P =", round(p(CAS), 3))

# Scénario 1 : effectuer le paiement pendant la journée
c = CAS.copy()
c["nuit"] = 0

print(
    "Meme paiement de jour : P =",
    round(p(c), 3)
)

# Scénario 2 : diminuer progressivement le montant
c = CAS.copy()

for v in np.arange(1800, 0, -10):

    c["montant"] = v

    if p(c) < 0.5:
        print(
            f"Montant <= {v} MAD : P =",
            round(p(c), 3)
        )
        break

# Scénario 3 : augmenter l'ancienneté
c = CAS.copy()

for a in range(30, 121):

    c["anciennete"] = a

    if p(c) < 0.5:
        print(
            f"Anciennete >= {a} mois : P =",
            round(p(c), 3)
        )
        break
