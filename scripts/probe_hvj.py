"""Tijdelijke controle: welke rijen geven de opgesplitste zoekvragen voor de verdachte arresten?"""
import json, sys
sys.path.insert(0, "scripts")
import fetch

src = next(s for s in json.load(open("sources.json")) if s["id"] == "hvjeu")
feed = next(f for f in src["feeds"] if f["type"] == "hvj")
exclude = fetch.HVJ_EXCLUDE.format(regex=feed["exclude_title"]) if feed.get("exclude_title") else ""
watch = {"62020TJ0313", "62020CJ0470", "62021CJ0331", "62019TJ0525"}
for name, branch in fetch.HVJ_BRANCHES.items():
    q = fetch.HVJ_QUERY.format(branch=branch.format(acts=",".join(f'"{a}"' for a in feed["acts"]), words="|".join(feed["title_words"])),
                               since=feed["since"], exclude=exclude, limit=feed.get("limit", 400))
    rows = fetch.sparql(feed["url"], q)
    odd = [r for r in rows if r["celex"]["value"] in watch or r["date"]["value"] >= "2026-12-12"]
    print(f"== {name}: {len(rows)} rijen")
    for r in odd:
        print("  ", r["celex"]["value"], json.dumps(r["date"]), (r.get("title_nl") or r.get("title_en") or {}).get("value", "")[:80])
