from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter

http = get_asgi_application()
from .routing import application as sockets

application = ProtocolTypeRouter({"http": http, "websocket": sockets})
