import logging
from .utils import discover_or_fail, discover, discover_bool

logger = logging.getLogger(__name__)

DEBUG = False
SECRET_KEY = discover_or_fail("DJANGO_SECRET_KEY")

ENABLE_GRAPHIQL = False

ALLOWED_HOSTS = discover_or_fail("DJANGO_ALLOWED_HOSTS").split(",")
CSRF_TRUSTED_ORIGINS = discover_or_fail("CSRF_TRUSTED_ORIGINS").split(",")

from .generic_settings import *

# Email

try:
    SEND_EMAILS = discover_bool("SEND_EMAILS")
except:
    SEND_EMAILS = False

EMAIL_ACCEPTATION_WARNING = discover_bool("EMAIL_ACCEPTATION_WARNING")
EMAIL_FROM = discover("EMAIL_FROM")

if SEND_EMAILS is True:
    EMAIL_HOST_USER = discover("EMAIL_HOST_USER")
    EMAIL_HOST_PASSWORD = discover("email_host_password")
    EMAIL_HOST = discover("EMAIL_HOST")
    EMAIL_PORT = discover("EMAIL_HOST_PORT")
    EMAIL_USE_TLS = True
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
else:
    EMAIL_BACKEND = 'django.core.mail.backends.filebased.EmailBackend'
    EMAIL_FILE_PATH = '/persistent/django-fake-email'

# SAML STUFF
try:
    from .prod_saml_settings import *

    # Only add the required apps/middleware if we could load the SAML config
    INSTALLED_APPS += SAML_APPS
    MIDDLEWARE += SAML_MIDDLEWARE

    LOGOUT_REDIRECT_URL = "/"
    LOGIN_REDIRECT_URL = "/"

    LOGIN_URL = "/saml/login/"
    LOGOUT_URL = "/saml/logout/"

except Exception as e:
    logger.warn("Exception:", e)
    logger.warn("Proceeding without SAML")
