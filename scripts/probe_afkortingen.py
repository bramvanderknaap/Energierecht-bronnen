"""Tijdelijke controle: hoeveel civiele uitspraken komen erbij door afkortingen van energiewetten (Wcw, Mbw, E-wet, Ew)?"""
import sys, time
import xml.etree.ElementTree as ET
from urllib.parse import urlencode
sys.path.insert(0, "scripts")
import civiel

maand = sys.argv[1]
y, m = map(int, maand.split("-"))
van, tot = f"{maand}-01", f"{y + m // 12}-{m % 12 + 1:02d}-01"
lijst = sorted({e["ecli"] for e in civiel.search(date=(van, tot))})
print(f"== {maand}: {len(lijst)} civiele uitspraken", flush=True)
hits, nieuw = 0, []
for ecli in lijst:
    try:
        r = civiel.fetch_ruling(ecli)
    except Exception as ex:
        print("  FOUT", ecli, ex)
        continue
    sig = civiel.signals(r)
    abbr = [l for l in sig["laws"] if l in civiel.ABBREVIATIONS]
    if not abbr:
        continue
    hits += 1
    met = civiel.relevance(sig)
    zonder = civiel.relevance({**sig, "laws": [l for l in sig["laws"] if l not in civiel.ABBREVIATIONS]})
    status = "NIEUW" if met and not zonder else ("al relevant" if zonder else "hennep")
    regel = f"  {ecli} | {', '.join(abbr)} | volledige naam: {[l for l in sig['laws'] if l not in civiel.ABBREVIATIONS][:3]} | {status} | {r['summary'][:140]}"
    print(regel, flush=True)
    if status == "NIEUW":
        nieuw.append(ecli)
print(f"-- {maand}: {hits} uitspraken met een afkorting, waarvan {len(nieuw)} nieuw relevant", flush=True)
