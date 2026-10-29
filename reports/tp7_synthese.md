\# Synthèse du TP7 — Orchestration MLOps



\## Comparaison entre Prefect, Node-RED et une chaîne CI



| Critère | Prefect | Node-RED | Chaîne CI (GitHub Actions / GitLab CI) |

|---|---|---|---|

| Déclenchement de l’exécution | Planification, par exemple chaque lundi à 6 h, ou lancement manuel. | Événement : clic sur un bouton, minuterie ou erreur d’un service. | Événement lié au dépôt : push, commit ou pull request. |

| Qui peut la modifier ? | Développeur qui modifie le workflow Python. | Utilisateur qui modifie les flux visuels et leurs nœuds. | Développeur qui modifie le fichier de configuration de la CI dans le dépôt. |

| Gestion des échecs | Détecte les erreurs, peut réessayer les tâches et permet de surveiller les exécutions. | Peut détecter les erreurs et déclencher des alertes grâce aux nœuds adaptés. | Signale l’échec d’une étape et empêche éventuellement la validation ou le déploiement du code. |

| Versionnement | Le code Python peut être versionné avec Git. | Les flux exportés en JSON peuvent être versionnés avec Git. | Le code et la configuration de la chaîne CI sont versionnés dans le dépôt Git. |

| Type de tâche adapté | Traitements Python récurrents, pipelines de données et réentraînement de modèles. | Automatisation événementielle, intégration de services et alertes sans écrire tout le programme. | Tests automatiques, vérification de la qualité du code et validation à chaque modification. |



\## Conclusion



Prefect permet d’exécuter et de surveiller des traitements récurrents écrits en Python. Node-RED relie ces traitements à des événements, comme un bouton, une minuterie ou une erreur de service, grâce à des flux visuels. Une chaîne d’intégration continue vérifie le code à chaque modification du dépôt. Ces trois outils sont complémentaires dans un projet MLOps.

