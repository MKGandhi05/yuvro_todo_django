"""
WSGI config for yuvro_todo project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'yuvro_todo.settings')

application = get_wsgi_application()
