# Copier ce fichier en appweb/local_settings.py et adapter les valeurs.
SECRET_KEY = 'remplacer-par-une-cle-secrete'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'appweb_db',
        'USER': 'postgres',
        'PASSWORD': 'votre-mot-de-passe',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
