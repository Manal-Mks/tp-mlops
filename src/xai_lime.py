from lime.lime_tabular import LimeTabularExplainer

from xai_commun import m, X, Xtr, CAS

# Première explication
ex0 = LimeTabularExplainer(
    Xtr.values,
    feature_names=list(X.columns),
    mode="classification",
    class_names=["legitime", "fraude"],
    random_state=0
)

print(
    "Regles :",
    [
        k for k, _ in ex0.explain_instance(
            CAS.values[0],
            m.predict_proba,
            num_features=4
        ).as_list()
    ]
)

# Tester deux tailles de voisinage
for n in [500, 2000]:

    print(f"\n--- {n} voisins : montant, nuit, anciennete, freq_24h")

    # Tester cinq graines aléatoires
    for graine in range(5):

        ex = LimeTabularExplainer(
            Xtr.values,
            feature_names=list(X.columns),
            mode="classification",
            class_names=["legitime", "fraude"],
            random_state=graine
        )

        e = dict(
            ex.explain_instance(
                CAS.values[0],
                m.predict_proba,
                num_features=4,
                num_samples=n
            ).as_list()
        )

        w = [
            next(v for k, v in e.items() if col in k)
            for col in X.columns
        ]

        print(
            f"Graine {graine} : "
            f"{w[0]:+.3f} {w[3]:+.3f} "
            f"{w[1]:+.3f} {w[2]:+.3f}"
        )
