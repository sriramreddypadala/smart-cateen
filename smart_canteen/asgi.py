"""
ASGI config for smart_canteen project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_canteen.settings')

application = get_asgi_application()
