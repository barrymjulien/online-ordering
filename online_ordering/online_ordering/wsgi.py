"""
WSGI config for online_ordering project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/wsgi/
"""

import os
from dotenv import load_dotenv, find_dotenv

from django.core.wsgi import get_wsgi_application

try:
    # Assuming .env is in the parent directory of wsgi.py (i.e., alongside manage.py)
    # For wsgi.py, the current working directory might be different, so find_dotenv is more robust.
    env_path = find_dotenv(filename='.env', raise_error_if_not_found=True, usecwd=False) # usecwd=False searches upwards
    load_dotenv(env_path)
    # print("DEBUG: .env loaded successfully from wsgi.py") # Print might not be visible in WSGI context
except IOError:
    # print("DEBUG: .env file not found or not readable for wsgi.py!") # Print might not be visible
    pass # Or handle error appropriately for WSGI
except Exception as e:
    # print(f"DEBUG: An unexpected error occurred loading .env in wsgi.py: {e}")
    pass

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'online_ordering.settings')

application = get_wsgi_application()
