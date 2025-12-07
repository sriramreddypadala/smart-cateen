"""
WSGI config for smart_canteen project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_canteen.settings')

application = get_wsgi_application()
