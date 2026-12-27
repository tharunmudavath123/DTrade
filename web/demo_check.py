import django
django.setup()
from django.test import Client
c = Client()
for path in ["/", "/markets/", "/account/login/", "/trade/BTC-USDT", "/static/exchange/css/style.css"]:
    response = c.get(path, secure=True)
    print(path, response.status_code)
    assert response.status_code == 200
assert c.post("/account/login/", secure=True).status_code == 302
assert c.get("/trade/BTC-USDT", secure=True).status_code == 200
