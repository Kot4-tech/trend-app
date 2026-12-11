import os
import base64
import requests
from dotenv import load_dotenv

load_dotenv()
a = os.environ["EBAY_APP_ID"]
b = os.environ["EBAY_CERT_ID"]

c = base64.b64encode(f"{a}:{b}".encode()).decode()
d = requests.post(
    "https://api.sandbox.ebay.com/identity/v1/oauth2/token",
    headers={"Authorization": f"Basic {c}", "Content-Type": "application/x-www-form-urlencoded"},
    data={"grant_type": "client_credentials", "scope": "https://api.ebay.com/oauth/api_scope"},
)
print("token status:", d.status_code)
e = d.json()["access_token"]

f = requests.get(
    "https://api.sandbox.ebay.com/buy/browse/v1/item_summary/search",
    headers={"Authorization": f"Bearer {e}", "X-EBAY-C-MARKETPLACE-ID": "EBAY_US"},
    params={"q": "chiikawa", "limit": "5"},
)
print("search status:", f.status_code)
g = f.json()
print("total:", g.get("total"))
for h in g.get("itemSummaries", []):
    print("-", h.get("title"), h.get("price"))
import json
with open("data/ebay_chiikawa.json", "w", encoding="utf-8") as f:
    json.dump({"total": g.get("total"), "items": g.get("itemSummaries", [])}, f, indent=2, ensure_ascii=False)
print("saved data/ebay_chiikawa.json")