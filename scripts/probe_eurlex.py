"""Tijdelijke controle: wetsvoorstellen over energie uit Cellar."""
import json, sys, time, collections
sys.path.insert(0, "scripts")
import fetch

src = next(s for s in json.load(open("sources.json")) if s["id"] == "eurlex")
feed = src["feeds"][0]
t0 = time.time()
items = fetch.eurlex_proposals(feed)
print(f"== {len(items)} voorstellen in {time.time() - t0:.0f}s; per jaar: {dict(sorted(collections.Counter(i['date'][:4] for i in items).items()))}")
print("== zonder NL-titel:", sum(1 for i in items if i["summary"]))
print("== 52026PC1150 erin:", any("52026PC1150" in i["url"] for i in items))
for i in items[:25]:
    print(f"   {i['date'][:10]} {i['title'][:150]}")
print("== willekeurig ouder:")
for i in items[60::25]:
    print(f"   {i['date'][:10]} {i['title'][:150]}")
# run
