"""Tijdelijke controle: opgesplitste zoekvraag met datum uit de titel, vergeleken met de databank."""
import json, sys
from datetime import date
sys.path.insert(0, "scripts")
import fetch

src = next(s for s in json.load(open("sources.json")) if s["id"] == "hvjeu")
feed = next(f for f in src["feeds"] if f["type"] == "hvj")
items = fetch.hvj_judgments(feed)
stored = {i["url"]: i for i in json.load(open("data/items.json"))["items"] if i.get("source") == "hvjeu"}
diff = [(i, stored[i["url"]]) for i in items if i["url"] in stored and i["date"][:10] != stored[i["url"]]["date"][:10]]
print(f"== {len(items)} arresten; in databank {len(stored)}; gemeenschappelijk {len([i for i in items if i['url'] in stored])}; "
      f"andere datum {len(diff)}; in de toekomst {len([i for i in items if i['date'][:10] > date.today().isoformat()])}")
for i, s in diff[:10]:
    print(f"   {i['title'][:60]} nieuw {i['date'][:10]} databank {s['date'][:10]}")
for i in items:
    if i["url"] not in stored:
        print(f"   NIEUW {i['date'][:10]} {i['title'][:90]}")
print("== nieuwste:", [i["date"][:10] for i in items[:6]])
