"""Tijdelijke controle via de open data van rechtspraak.nl: vallen civiele subrechtsgebieden onder de zoekopdracht civielRecht?"""
import re, sys, time
import xml.etree.ElementTree as ET
from urllib.parse import urlencode
sys.path.insert(0, "scripts")
import civiel

raw = civiel.download("https://data.rechtspraak.nl/Waardelijst/Rechtsgebieden").decode("utf-8", "replace")
ids = sorted(set(re.findall(r"rechtsgebied#(civielRecht\w*)", raw)))
print("CIVIELE RECHTSGEBIEDEN", ids)

def eclis(subject, van, tot):
    q = [("subject", f"http://psi.rechtspraak.nl/rechtsgebied#{subject}"), ("type", "Uitspraak"), ("return", "DOC"),
         ("date", van), ("date", tot)]
    found, start = set(), 0
    while True:
        root = ET.fromstring(civiel.download("https://data.rechtspraak.nl/uitspraken/zoeken?" + urlencode(q + [("max", 1000), ("from", start)])))
        page = [c.text for e in root if civiel.local(e.tag) == "entry" for c in e if civiel.local(c.tag) == "id"]
        found |= set(page)
        if len(page) < 1000:
            return found
        start += 1000
        time.sleep(1)

for van, tot in [("2025-10-01", "2025-10-31"), ("2023-03-01", "2023-03-31")]:
    hoofd = eclis("civielRecht", van, tot)
    print(van, "civielRecht", len(hoofd))
    for s in ids:
        if s == "civielRecht":
            continue
        sub = eclis(s, van, tot)
        print(f"  {s}: {len(sub)}, niet in civielRecht: {len(sub - hoofd)} {sorted(sub - hoofd)[:5]}", flush=True)
        time.sleep(0.5)
