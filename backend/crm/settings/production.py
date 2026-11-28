from .base import *

DEBUG = False

# SSL и куки
SECURE_SSL_REDIRECT = os.environ.get('SECURE_SSL_REDIRECT', 'False') == 'True'
SESSION_COOKIE_SECURE = os.environ.get('SESSION_COOKIE_SECURE', 'False') == 'True'
CSRF_COOKIE_SECURE = os.environ.get('CSRF_COOKIE_SECURE', 'False') == 'True'

# CSRF: объединяем base.py и env, обрезаем пробелы, убираем пустые
_env_csrf = os.environ.get('CSRF_TRUSTED_ORIGINS', '')
if _env_csrf:
    _csrf_from_env = [o.strip() for o in _env_csrf.split(',') if o.strip()]
    CSRF_TRUSTED_ORIGINS = list(set(CSRF_TRUSTED_ORIGINS + _csrf_from_env))
# иначе остаётся то, что было в base.py

# CORS — аналогично
_env_cors = os.environ.get('CORS_ALLOWED_ORIGINS', '')
if _env_cors:
    _cors_from_env = [o.strip() for o in _env_cors.split(',') if o.strip()]
    CORS_ALLOWED_ORIGINS = list(set(CORS_ALLOWED_ORIGINS + _cors_from_env))



EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', 587))
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '')
EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS', 'True') == 'True'


# ============ GigaChat ============
GIGACHAT_AUTH_KEY = os.environ.get('GIGACHAT_AUTH_KEY', '')

# ============ Логирование ============
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'httpx': {'level': 'WARNING', 'propagate': True},
        'httpcore': {'level': 'WARNING', 'propagate': True},
        'telegram': {'level': 'INFO', 'propagate': True},
        'telegram.ext': {'level': 'INFO', 'propagate': True},
        'telegram.request': {'level': 'WARNING', 'propagate': True},
    },
}
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL', EMAIL_HOST_USER)
# ============ Напоминания ============
OWNER_CHAT_ID = os.environ.get('OWNER_CHAT_ID', '')
YANDEX_SPEECHKIT_API_KEY = os.environ.get('YANDEX_SPEECHKIT_API_KEY', '')
TELEGRAM_PROXY_URL = os.environ.get('TELEGRAM_PROXY_URL', '')