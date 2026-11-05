# Fiche modele - detection-fraude

## Usage prevu
Signaler une transaction pour verification humaine.
Le client recoit une raison et un contrefactuel.

## Usages exclus
Blocage definitif sans revue humaine.
Octroi de credit.

## Donnees
transactions.csv, 5000 lignes, 11,4 % de fraudes.

## Performances
F1 : 0.8636
Precision : 0.8769
Rappel : 0.8507

## Explicabilite
SHAP TreeExplainer par decision.
Graphiques globaux journalises dans MLflow.

Variables les plus influentes :
montant, anciennete, nuit, freq_24h.

## Equite
Groupe A : fausses alertes 1,08 %.
Groupe B : fausses alertes 2,13 %.
Groupe A/B fictif pour le TP.

## Alternatives interpretables
Logistique avec log(montant) : F1 0.8593.
EBM : F1 0.8538.

## Limites connues
- Les données utilisées sont simulées.
- Les groupes A/B sont fictifs.
- Les explications SHAP et LIME dépendent du modèle et des données.
- Les contrefactuels ne garantissent pas l'acceptation d'une transaction.
- Le modèle nécessite une validation humaine avant toute décision définitive.

## Revue
Auteurs : à compléter.
Revue prévue dans 6 mois.
