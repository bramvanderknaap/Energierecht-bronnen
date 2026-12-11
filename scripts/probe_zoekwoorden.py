"""Tijdelijke controle: hoeveel civiele uitspraken komen erbij door de zoekwoorden van Wintervlam (december 2026)?"""
import re, sys
sys.path.insert(0, "scripts")
import civiel

NEW_COMPANIES = {"taqa", "ttep", "ebn"}


def old(sig):
    """De signalen zoals de selectie ze vóór deze wijziging zag."""
    return {**sig,
            "laws": [l for l in sig["laws"] if l != "drinkwaterwet"],
            "search_terms": [],
            "parties": [p for p in sig["parties"] if p.lower() not in NEW_COMPANIES],
            "summary_terms": {k: v for k, v in sig["summary_terms"].items()
                              if k != "subsidie" and k not in NEW_COMPANIES and k != "drinkwaterwet"}}


def context(text, sig):
    pats = [civiel.SEARCH_TERMS[t] for t in sig["search_terms"]] + [re.compile(r"drinkwaterwet|taqa|ttep|\bebn\b", re.I)]
    for p in pats:
        m = p.search(text)
        if m:
            return text[max(0, m.start() - 90):m.end() + 90]
    return ""


maand = sys.argv[1]
y, m = map(int, maand.split("-"))
van, tot = f"{maand}-01", f"{y + m // 12}-{m % 12 + 1:02d}-01"
lijst = sorted({e["ecli"] for e in civiel.search(date=(van, tot))})
print(f"== {maand}: {len(lijst)} civiele uitspraken", flush=True)
nieuw = 0
for ecli in lijst:
    try:
        r = civiel.fetch_ruling(ecli)
    except Exception as ex:
        print("  FOUT", ecli, ex)
        continue
    sig = civiel.signals(r)
    met, zonder = civiel.relevance(sig), civiel.relevance(old(sig))
    if met and not zonder:
        nieuw += 1
        print(f"  NIEUW {ecli} | {met[0]}: {met[1]} | {', '.join(sig['subject'])[:60]}\n"
              f"     samenvatting: {r['summary'][:200]}\n     context: …{context(r['text'], sig)}…", flush=True)
print(f"-- {maand}: {nieuw} uitspraken nieuw relevant", flush=True)
