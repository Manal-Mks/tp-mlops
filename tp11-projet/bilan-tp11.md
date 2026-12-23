# TP 11 - Bilan

Parcours mobile : React Native. Appareil : navigateur.
Modele : probabilite 0.6738 pour Mme Benali.

## CORS (etape 2)
| Page web              | Code | Resultat  |
|-----------------------|------|-----------|
| http://localhost:8081 | 200  | autorisee |
| http://localhost:8082 | 200  | autorisee |
| http://localhost:9999 | 400  | REFUSEE   |

## Contrat (etape 3)
| Champ envoye | Type    | Bornes                   |
|--------------|---------|--------------------------|
| montant      | decimal | plus de 0, max 1 000 000 |
| anciennete   | entier  | 0 a 600                  |
| freq_24h     | entier  | 0 a 500                  |
| nuit         | entier  | 0 ou 1                   |

| Champ renvoye  | Type    |
|----------------|---------|
| fraude         | booleen |
| probabilite    | decimal |
| version_modele | texte   |
| id_requete     | texte   |

Codes : 200 reussi, 401 mauvaise cle, 422 donnees invalides, 429 trop de requetes.

## Flask et Django (etapes 4 a 9)
| Test          | Flask v1                                  | Flask v2                     | Django                                  |
|---------------|-------------------------------------------|------------------------------|-----------------------------------------|
| Mme Benali    | Fraude probable, 0.6738                   | Fraude probable, 0.6738      | Fraude probable, 0.6738, ref. b0a8978f  |
| montant = -5  | Transaction normale, 0.0011 (absurde)     | Valeur hors bornes : montant | refuse : valeur superieure ou egale a 0,01 |
| montant = abc | Tous les champs doivent etre des nombres. | meme message                 | sans objet                              |
| API arretee   | sans objet                                | sans objet                   | Service de prediction indisponible      |

Autres dossiers testes dans Django :
| Dossier               | Verdict             | Probabilite | Reference |
|-----------------------|---------------------|-------------|-----------|
| 250, 84, 1, jour      | Transaction normale | 0.0         | 93f651d9  |
| 12000, 2, 15, nuit    | Fraude probable     | 1.0         | da41105e  |

Historique dans l'administration : 7 verifications. Le montant -5 n'y figure pas,
car il est refuse avant l'appel a l'API.

## Plan de tests (etape 17)
| # | Test               | Message attendu                         | Obtenu                               | Capture |
|---|--------------------|-----------------------------------------|--------------------------------------|---------|
| 1 | Mme Benali         | verdict, probabilite, version, ref.     | Fraude, 0.6738, 1.0.0, 3da5b70b      | jointe  |
| 2 | montant = -5       | Donnees saisies invalides.              | conforme                             | jointe  |
| 3 | mauvaise cle       | Application non autorisee.              | conforme                             | jointe  |
| 4 | conteneur arrete   | Pas de connexion / Service indisponible | conforme (mobile et Django)          | jointe  |
| 5 | API muette         | Le service ne repond pas, reessayez.    | conforme, apres environ 8 s          | jointe  |
| 6 | sans CORS (web)    | Pas de connexion au service.            | conforme, blocked by CORS policy     | jointe  |
| 7 | Django, montant -5 | refuse, aucune ligne dans le journal    | conforme                             | jointe  |
| 8 | mode avion (tel.)  | Pas de connexion au service.            | sans objet : test dans le navigateur | -       |

## Trace (etape 16)
Reference application : 3da5b70b. Reference Django : 7ede3b83.
Lignes du journal :

    2026-12-23 13:36:30,398 INFO prediction id=3da5b70b version=1.0.0 proba=0.6738 duree_ms=27.1
    2026-12-23 13:37:19,065 INFO prediction id=7ede3b83 version=1.0.0 proba=0.6738 duree_ms=23.8
