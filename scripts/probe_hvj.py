"""Tijdelijke controle: waar komen de verkeerde datums (2030, vandaag) vandaan?"""
import sys
sys.path.insert(0, "scripts")
import fetch

EP = "https://publications.europa.eu/webapi/rdf/sparql"
P = "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>\nPREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n"
for celex in ["62020TJ0313", "62020CJ0470", "62021CJ0331"]:
    print(f"== {celex}")
    q = P + f"""SELECT ?w ?d (DATATYPE(?d) AS ?t) WHERE {{ ?w cdm:resource_legal_id_celex ?c . FILTER(STR(?c) = "{celex}")
      ?w cdm:work_date_document ?d }}"""
    for r in fetch.sparql(EP, q, timeout=120, attempts=1):
        print(f"   werk {r['w']['value']} datum {r['d']['value']} type {r.get('t', {}).get('value')}")
    q = P + f"""SELECT ?celex (MIN(?d) AS ?date) (MAX(?d) AS ?max) (COUNT(*) AS ?n) WHERE {{ ?w cdm:resource_legal_id_celex ?celex ; cdm:work_date_document ?d .
      FILTER(STR(?celex) = "{celex}") }} GROUP BY ?celex"""
    for r in fetch.sparql(EP, q, timeout=120, attempts=1):
        print(f"   MIN {r['date']} MAX {r['max']['value']} n {r['n']['value']}")
    q = P + f"""SELECT ?celex (MIN(?d) AS ?date) (SAMPLE(?nl) AS ?title_nl) WHERE {{
      ?w cdm:resource_legal_id_celex ?celex ; cdm:work_date_document ?d . FILTER(STR(?celex) = "{celex}")
      OPTIONAL {{ ?e cdm:expression_belongs_to_work ?w ; cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/NLD> ; cdm:expression_title ?nl }}
    }} GROUP BY ?celex"""
    for r in fetch.sparql(EP, q, timeout=120, attempts=1):
        print(f"   met titel: MIN {r['date']}")
