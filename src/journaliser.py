import json
import mlflow

mlflow.set_tracking_uri("http://127.0.0.1:5000")

mlflow.set_experiment("tp8-explicabilite")

with mlflow.start_run(run_name="xai-foret-v1"):

    # Enregistrer les graphiques explicatifs
    fichiers = [
        "shap_global.png",
        "shap_benali.png",
        "shap_montant.png",
        "pdp_ice.png",
        "monotonie.png"
    ]

    for f in fichiers:
        mlflow.log_artifact(
            "reports/" + f,
            artifact_path="explications"
        )

    # Enregistrer les métriques
    with open("reports/metrics.json", encoding="utf-8") as f:
        metrics = json.load(f)

    mlflow.log_metrics({
        "f1": metrics["f1"],
        "ecart_fausses_alertes": 0.0105
    })

    # Enregistrer la fiche modèle
    mlflow.log_artifact("MODEL_CARD.md")

    mlflow.set_tag(
        "revue",
        "a valider par le metier"
    )

    print("Explications et fiche modele journalisees")
