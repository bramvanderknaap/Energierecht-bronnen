"""Tijdelijke controle: welke uitspraken in een voorbeeldmaand noemen de energiewetten, per rechtsgebied,
en staan de civiele daarvan in het archief? Alleen via de open data van rechtspraak.nl."""
import collections, json, re, sys, time
import xml.etree.ElementTree as ET
from urllib.parse import urlencode
sys.path.insert(0, "scripts")
import civiel

WETTEN = {
    "Elektriciteitswet 1998": r"\belektriciteitswet",
    "Gaswet": r"\bgaswet",
    "Energiewet": r"\benergiewet",
    "Mijnbouwwet": r"\bmijnbouwwet",
    "Warmtewet": r"\bwarmtewet",
    "Wet collectieve warmte": r"\bwet collectieve warmte",
    "Wet weerbaarheid kritieke entiteiten": r"\bwet weerbaarheid kritieke entiteiten|\bwwke\b",
}
GEBIEDEN = {"civiel": ["civielRecht"], "overig": ["bestuursrecht", "belastingrecht", "strafrecht", "internationaalPubliekrecht"]}
maand, groep = sys.argv[1], sys.argv[2]
y, m = map(int, maand.split("-"))
van = f"{maand}-01"
tot = f"{y + m // 12}-{m % 12 + 1:02d}-01"
archief = {i["url"].split("id=")[-1] for i in civiel.load_archive()}

def eclis(subject):
    q = [("subject", f"http://psi.rechtspraak.nl/rechtsgebied#{subject}"), ("type", "Uitspraak"), ("return", "DOC"),
         ("date", van), ("date", tot)]
    found, start = [], 0
    while True:
        root = ET.fromstring(civiel.download("https://data.rechtspraak.nl/uitspraken/zoeken?" + urlencode(q + [("max", 1000), ("from", start)])))
        page = [c.text for e in root if civiel.local(e.tag) == "entry" for c in e if civiel.local(c.tag) == "id"]
        found += page
        if len(page) < 1000:
            return found
        start += 1000
        time.sleep(1)

for gebied in GEBIEDEN[groep]:
    lijst = sorted(set(eclis(gebied)))
    print(f"== {maand} {gebied}: {len(lijst)} uitspraken", flush=True)
    per_wet, voorbeelden, t0 = collections.Counter(), collections.defaultdict(list), time.time()
    for n, ecli in enumerate(lijst):
        try:
            r = civiel.fetch_ruling(ecli)
        except Exception as ex:
            print("  FOUT", ecli, ex)
            continue
        low = r["text"].lower()
        hits = [w for w, p in WETTEN.items() if re.search(p, low)]
        if not hits:
            continue
        sub = "; ".join(s for s in r["subject"])[:60]
        henn = sum(low.count(w) for w in civiel.EXCLUDE)
        in_archief = ecli in archief
        for w in hits:
            per_wet[w] += 1
        status = "in archief" if in_archief else ("hennep" if henn else "ONTBREEKT")
        regel = f"  {ecli} | {r['instantie'][:40]} | {sub} | {', '.join(hits)} | {status} (hennep {henn}x) | {r['summary'][:120]}"
        voorbeelden[status].append(regel)
        if (n + 1) % 500 == 0:
            print(f"  ... {n + 1} gelezen ({time.time() - t0:.0f}s)", flush=True)
    print(f"-- {gebied}: per wet {dict(per_wet)}", flush=True)
    for status, regels in voorbeelden.items():
        print(f"-- {gebied} {status}: {len(regels)}")
        for r in regels[:40]:
            print(r)
