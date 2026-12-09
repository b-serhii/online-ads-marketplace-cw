"""Run against a freshly seeded LOCAL demo API."""
import json
import os
from urllib.error import HTTPError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen

base = os.getenv("DEMO_API", "http://localhost:8000").rstrip("/")
if urlparse(base).hostname not in ("127.0.0.1", "localhost"):
    raise SystemExit("Use local demo API")


def call(method, path, data=None, token=None, form=False):
    headers = {"Authorization": "Bearer " + token} if token else {}
    body = None
    if data is not None:
        body = urlencode(data).encode() if form else json.dumps(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded" if form else "application/json"
    try:
        result = urlopen(Request(base + path, body, headers, method=method), timeout=10)
    except HTTPError as error:
        result = error
    with result:
        return result.status, json.load(result)


def check(test, ok, observed):
    print(f"{test}: {observed}", flush=True)
    if not ok:
        raise AssertionError(test)


def login(name):
    code, body = call("POST", "/auth/login", {"email": name + "@example.org", "password": "DemoMarket2026"})
    assert code == 200
    return body["access_token"]


seller = login("seller")
admin = login("admin")
check("T01", bool(seller), "200, bearer")
code, ads = call("GET", "/ads/")
titles = [ad["title"] for ad in ads]
check("T02", code == 200 and {"Ноутбук Оріон", "Настільна лампа"} <= set(titles), (code, titles))
fields = dict(title="Контрольна шафа", description="Демонстрація", price=0, category="Дім і сад")
code, ad = call("POST", "/ads/", fields, seller, True)
check("T03", code == 200 and ad["price"] == 0 and ad["title"] == fields["title"], (code, ad.get("price")))
path = "/ads/" + str(ad["id"])
try:
    code, edited = call("PUT", path, dict(fields, price=350), seller, True)
    check("T04", code == 200 and edited["price"] == 350, (code, edited.get("price")))
    code, _ = call("PUT", path, dict(fields, price=-1), seller, True)
    _, persisted = call("GET", path)
    check("T05", code == 422 and persisted["price"] == 350, (code, persisted["price"]))
    code, _ = call("GET", "/admin/ads", token=seller)
    check("T06", code == 403, code)
    code, _ = call("DELETE", path.replace("/ads/", "/admin/ads/"), token=admin)
    after, _ = call("GET", path)
    check("T07", (code, after) == (200, 404), (code, after))
finally:
    call("DELETE", path, token=seller)
