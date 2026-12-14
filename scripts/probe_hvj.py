"""Tijdelijke controle: werkt de opgesplitste zoekvraag naar arresten van het Hof van Justitie?"""
import json, sys, time
sys.path.insert(0, "scripts")
import fetch

src = next(s for s in json.load(open("sources.json")) if s["id"] == "hvjeu")
feed = next(f for f in src["feeds"] if f["type"] == "hvj")
t0 = time.time()
items = fetch.hvj_judgments(feed)
print(f"== {len(items)} arresten in {time.time() - t0:.0f}s; nieuwste: {[i['date'][:10] + ' ' + i['title'][:60] for i in items[:5]]}")
have = {i["url"] for i in json.load(open("data/items.json"))["items"] if i.get("source") == "hvjeu"} if isinstance(json.load(open("data/items.json")), dict) else set()
print(f"== waarvan nieuw t.o.v. data/items.json: {len([i for i in items if i['url'] not in have])} (databank heeft {len(have)})")
