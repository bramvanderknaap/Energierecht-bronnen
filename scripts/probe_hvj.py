"""Tijdelijke controle: welke datumvelden heeft een arrest in Cellar, en welke klopt met de uitspraakdatum?"""
import json, sys
sys.path.insert(0, "scripts")
import fetch

EP = "https://publications.europa.eu/webapi/rdf/sparql"
# Stadtwerke Leipzig T-313/20 (arrest 17-5-2023), Veejaam C-470/20 (15-12-2022), EDP C-331/21 (26-10-2023), Eneco Wind C-325/25 (26-11-2026)
for celex in ["62020TJ0313", "62020CJ0470", "62021CJ0331", "62025CJ0325"]:
    q = f"""PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT DISTINCT ?p ?o WHERE {{ ?w cdm:resource_legal_id_celex ?c . FILTER(STR(?c) = "{celex}")
  ?w ?p ?o . FILTER(isLiteral(?o) && (datatype(?o) = xsd:date || datatype(?o) = xsd:dateTime)) }}"""
    rows = fetch.sparql(EP, q, timeout=120, attempts=1)
    print(f"== {celex}")
    for r in rows:
        print(f"   {r['p']['value'].rsplit('#', 1)[-1]:55s} {r['o']['value']}")
