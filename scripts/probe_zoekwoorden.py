"""Tijdelijke controle: waarom vallen deze uitspraken op een zoekwoord, en gaan ze over energie?"""
import re, sys
sys.path.insert(0, "scripts")
import civiel

for ecli in ["ECLI:NL:GHAMS:2025:2664", "ECLI:NL:RBMNE:2023:1043", "ECLI:NL:GHARL:2017:10443", "ECLI:NL:OGEAC:2017:220"]:
    r = civiel.fetch_ruling(ecli)
    sig = civiel.signals(r)
    low = r["text"].lower()
    print(f"== {ecli} | {', '.join(sig['subject'])}")
    print(f"   energiewoorden: {sig['energy_words']} | text_terms: {sig['text_terms']} | subsidie: {low.count('subsidie')} | "
          f"duurzame energie: {low.count('duurzame energie')} | lengte: {len(low)}")
    for t in sig["search_terms"]:
        for m in list(civiel.SEARCH_TERMS[t].finditer(r["text"]))[:6]:
            print(f"   {t}: …{r['text'][max(0, m.start() - 70):m.end() + 50]}…")
    print("   energie-context:", [m.group(0) for m in civiel.ENERGY_WORDS.finditer(low)][:15], flush=True)
