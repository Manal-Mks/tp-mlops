# TP 11 - Projet fraude : modele + API REST + applications web et mobile

## API (dossier api/, port 8000)
Dans un conteneur, depuis ce dossier :

    docker build -t fraude-api:tp11 api
    docker run -d --name fraude-tp11 -p 8000:8000 --env-file api/.env fraude-api:tp11

Ou sans conteneur :

    cd api
    uvicorn api.main:app --host 0.0.0.0 --port 8000 --env-file .env

Le fichier api/.env n'est pas commite. Il faut le creer avec ces deux lignes :

    API_KEY=cle-app-mobile-tp11
    ORIGINES_WEB=http://localhost:8081,http://localhost:8082

ORIGINES_WEB : pages web autorisees a appeler l'API, separees par des virgules.
Apres toute modification de .env : redemarrer l'API, ou supprimer et relancer le conteneur.
Verification (depuis api/) : python verifier_cors.py

## Applications web (depuis ce dossier)
Installation : pip install flask django

Flask (modele dans le site) :

    flask --app web_flask/app run --port 5000

Django (appelle l'API) :

    cd web_django
    python manage.py migrate
    python manage.py runserver 8080

Historique Django : http://localhost:8080/admin/ (compte : python manage.py createsuperuser)

## Application mobile
Parcours choisi : React Native (app_mobile/)

    cd app_mobile
    npm install
    npm run web

Adresse : http://localhost:8081. Adresse et cle de l'API : src/config.js

## Contrat
POST /v1/predict, en-tete X-API-Key
- envoi : {montant, anciennete, freq_24h, nuit}
- reponse : {fraude, probabilite, version_modele, id_requete}
- test : Mme Benali (1800, 30, 4, 1) -> probabilite 0.6738 avec notre modele

## Ports
8000 API, 5000 Flask, 8080 Django, 8081 Expo web, 8998 serveur muet
