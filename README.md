# appweb — Librairie Django

Petite application web Django qui affiche une liste de livres (titre, auteur, description) stockés en base (SQLite par défaut, PostgreSQL en option).

## Structure

- `appweb/` — configuration du projet (settings, urls)
- `backend/` — modèles : `Livres`, `Commentaires`, `Notes`
- `frontend/` — vue et template d'affichage (`/` → liste des livres)

## Démarrage rapide (SQLite)

Sans configuration, le projet utilise SQLite : rien d'autre à installer.

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Linux/macOS : source venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optionnel, pour /admin
python manage.py runserver
```

L'application est disponible sur http://127.0.0.1:8000/.

## Utiliser PostgreSQL

Prérequis : PostgreSQL avec une base `appweb_db` et `pip install -r requirements.txt` (inclut psycopg2). Deux options :

- copier `appweb/local_settings.example.py` en `appweb/local_settings.py` (ignoré par git) et renseigner `SECRET_KEY` et les identifiants ;
- ou définir les variables d'environnement `DB_PASSWORD` (active PostgreSQL), et si besoin `DB_NAME`, `DB_USER`, `DB_HOST`, `DB_PORT`, `DJANGO_SECRET_KEY`.

Puis `python manage.py migrate`.
