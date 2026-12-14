"""Tijdelijke controle: hoe staat een wetsvoorstel (COM, CELEX 5....PC....) in Cellar?"""
import sys
sys.path.insert(0, "scripts")
import fetch

EP = "https://publications.europa.eu/webapi/rdf/sparql"
P = "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>\nPREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n"
for celex in ["52026PC1150", "52021PC0803", "52023PC0148"]:
    print(f"== {celex}")
    q = P + f"""SELECT DISTINCT ?p ?o WHERE {{ ?w cdm:resource_legal_id_celex ?c . FILTER(STR(?c) = "{celex}") ?w ?p ?o .
      FILTER(!isLiteral(?o) || STRLEN(STR(?o)) < 200) }} LIMIT 300"""
    try:
        for r in fetch.sparql(EP, q, timeout=120, attempts=1):
            p = r["p"]["value"].rsplit("#", 1)[-1].rsplit("/", 1)[-1]
            if any(k in p for k in ("subject", "concept", "date", "type", "title", "procedure", "directory", "author", "created_by", "number", "eurovoc", "is_about")):
                print(f"   {p:60s} {r['o']['value'][:110]}")
    except Exception as e:
        print("   FOUT", e)
    q = P + f"""SELECT ?t WHERE {{ ?w cdm:resource_legal_id_celex ?c . FILTER(STR(?c) = "{celex}")
      ?e cdm:expression_belongs_to_work ?w ; cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/NLD> ; cdm:expression_title ?t }}"""
    try:
        for r in fetch.sparql(EP, q, timeout=120, attempts=1):
            print("   NL-titel:", r["t"]["value"][:250])
    except Exception as e:
        print("   FOUT titel", e)
