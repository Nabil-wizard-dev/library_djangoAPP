# appweb — Librairie Django

Petite application web Django qui affiche une liste de livres (titre, auteur, description) stockés dans PostgreSQL.

## Structure

- `appweb/` — configuration du projet (settings, urls)
- `backend/` — modèles : `Livres`, `Commentaires`, `Notes`
- `frontend/` — vue et template d'affichage (`/` → liste des livres)

## Prérequis

- Python 3.10+
- PostgreSQL avec une base `appweb_db`

## Installation

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Linux/macOS : source venv/bin/activate)
pip install -r requirements.txt

cp appweb/local_settings.example.py appweb/local_settings.py
# puis renseigner SECRET_KEY et les identifiants PostgreSQL

python manage.py migrate
python manage.py createsuperuser   # optionnel, pour /admin
python manage.py runserver
```

L'application est disponible sur http://127.0.0.1:8000/.

## Configuration

Les secrets ne sont pas versionnés. Deux options :

- `appweb/local_settings.py` (ignoré par git), à créer à partir de `local_settings.example.py`
- ou les variables d'environnement `DJANGO_SECRET_KEY` et `DB_PASSWORD`
