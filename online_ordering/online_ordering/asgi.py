"""
ASGI config for online_ordering project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

import os
from dotenv import load_dotenv, find_dotenv

from django.core.asgi import get_asgi_application

try:
    # Assuming .env is in the parent directory of asgi.py (i.e., alongside manage.py)
    env_path = find_dotenv(filename='.env', raise_error_if_not_found=True, usecwd=False) # usecwd=False searches upwards
    load_dotenv(env_path)
    # print("DEBUG: .env loaded successfully from asgi.py") # Print might not be visible
except IOError:
    # print("DEBUG: .env file not found or not readable for asgi.py!") # Print might not be visible
    pass # Or handle error appropriately for ASGI
except Exception as e:
    # print(f"DEBUG: An unexpected error occurred loading .env in asgi.py: {e}")
    pass

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'online_ordering.settings')

application = get_asgi_application()
