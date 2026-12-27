"""Single-process Render guest demo. No real accounts or deposits."""
import secrets
from .base import *

SECRET_KEY = secrets.token_urlsafe(64)
DEBUG = False
ALLOWED_HOSTS = [os.environ.get("RENDER_EXTERNAL_HOSTNAME", "localhost"), "127.0.0.1", "testserver"]
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = True
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "demo.sqlite3"}}
CHANNEL_LAYERS = {"default": {"BACKEND": "channels.layers.InMemoryChannelLayer"}}
INSTALLED_APPS = DJANGO_APPS + LOCAL_APPS + ["django_gravatar", "channels"]
MIDDLEWARE = [m for m in MIDDLEWARE if not m.startswith("corsheaders")]
context = TEMPLATES[0]["OPTIONS"]["context_processors"]
TEMPLATES[0]["OPTIONS"]["context_processors"] = [c for c in context if not c.startswith("social_django")]
AUTHENTICATION_BACKENDS = ["django.contrib.auth.backends.ModelBackend"]
ROOT_URLCONF = "config.demo_urls"
ASGI_APPLICATION = "config.demo_asgi.application"
PASSWORD_HASHERS = ["django.contrib.auth.hashers.PBKDF2PasswordHasher"]
