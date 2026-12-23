
import logging
import time
import uuid

import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field


# Version du modele
VERSION_MODELE = "1.0.0"

# Configuration du journal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

journal = logging.getLogger("fraude-api")

# Etape 1 : charger le modele une seule fois au demarrage
modele = joblib.load("models/model.pkl")

# Creation de l'application FastAPI
app = FastAPI(
    title="API de detection de fraude",
    version=VERSION_MODELE
)


# Etape 2 : schema des donnees recues
class Transaction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    montant: float = Field(
        gt=0,
        le=1_000_000,
        description="montant en MAD"
    )

    anciennete: int = Field(
        ge=0,
        le=600,
        description="anciennete du compte, en mois"
    )

    freq_24h: int = Field(
        ge=0,
        le=500,
        description="operations sur les 24 dernieres heures"
    )

    nuit: int = Field(
        ge=0,
        le=1,
        description="1 si l'operation a lieu la nuit"
    )


# Etape 3 : schema de la reponse
class Prediction(BaseModel):
    fraude: bool
    probabilite: float
    version_modele: str
    id_requete: str


# Etape 4 : premiere route
@app.get("/health")
def health():
    return {
        "statut": "ok",
        "modele_charge": modele is not None
    }


# Etape 4 : deuxieme route
@app.get("/v1/model-info")
def model_info():
    return {
        "version_modele": VERSION_MODELE,
        "variables": list(modele.feature_names_in_)
    }


# Etape 4 : troisieme route
@app.post("/v1/predict", response_model=Prediction)
def predict(t: Transaction):

    debut = time.perf_counter()

    X = pd.DataFrame([t.model_dump()])

    p = float(modele.predict_proba(X)[0, 1])

    rid = uuid.uuid4().hex[:8]

    duree = (time.perf_counter() - debut) * 1000

    # Etape 5 : journaliser sans enregistrer les donnees du client
    journal.info(
        "prediction id=%s version=%s proba=%.4f duree_ms=%.1f",
        rid,
        VERSION_MODELE,
        p,
        duree
    )

    return Prediction(
        fraude=p > 0.5,
        probabilite=round(p, 4),
        version_modele=VERSION_MODELE,
        id_requete=rid
    )
