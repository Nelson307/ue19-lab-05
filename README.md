\# ue19-lab-05



Application Python 3 qui interroge l'API publique \*\*JokeAPI\*\* avec `requests` pour afficher une blague en ligne de commande, packagée avec Docker.



\## Fonctionnalités



\- Interroge `https://v2.jokeapi.dev/joke/Any?safe-mode` via `requests`.

\- Gère les blagues simples (`single`) et les blagues question/réponse (`twopart`).

\- Affiche un message d'erreur explicite en cas de problème réseau ou API.



\## Installation et exécution en local



```bash

python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

python app.py

