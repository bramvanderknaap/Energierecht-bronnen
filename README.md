# Energierecht Bronnen

Een website die publicaties en rechtsbronnen over energierecht op één plek verzamelt:
ACM, ACER, de Europese Commissie (DG Energie), CEER, de Rijksoverheid, uitspraken van het CBb en de civiele rechter (sinds 2010), arresten van het Hof van Justitie van de EU en wetsvoorstellen van de Europese Commissie (EUR-Lex).

## Hoe werkt het?

- `sources.json` – de lijst met bronnen, hun nieuwsfeeds en vaste links. Een bron toevoegen of aanpassen doe je hier.
- `scripts/fetch.py` – haalt de nieuwste publicaties op en zet ze in `data/items.json`. Maakt ook de RSS-feed `data/feed.xml`.
- `.github/workflows/update.yml` – laat GitHub dit script elke dag automatisch draaien (gepland om 03:17 UTC; GitHub start geplande runs vaak uren later).
- `index.html`, `style.css`, `app.js` – de website zelf, gepubliceerd via GitHub Pages.
- `assets/` – het logo, de lettertypen (Bricolage Grotesque en Inter, zelf gehost in `assets/fonts/`) en de foto's (`assets/foto/`, met makers en licenties in `assets/foto/LICENTIES.txt`). De stijl volgt wintervlam.eu.

## Wetsvoorstellen (EUR-Lex)

De bron `eurlex` haalt wetsvoorstellen van de Europese Commissie (COM-documenten, CELEX `5....PC....`) sinds 2019 op uit dezelfde
databank van het Publicatiebureau als de arresten (Cellar, feed type `eurlex` in `scripts/fetch.py`). Een voorstel telt als het
onder het onderwerp Energie is ingedeeld of door het directoraat-generaal Energie is opgesteld; dat laatste staat er bij een nieuw
voorstel meteen bij. Zolang er geen Nederlandse vertaling is, staat de Engelse titel erbij. Machtigingen aan lidstaten voor een
verlaagd belastingtarief op energie (Richtlijn 2003/96) vallen af (`exclude_title`).

## Arresten van het Hof van Justitie

De arresten komen uit de databank van het Publicatiebureau van de EU (de SPARQL-dienst van Cellar), niet van een nieuwsfeed.
Een arrest van het Hof of het Gerecht sinds 2019 telt als relevant als het onder het onderwerp Energie is ingedeeld, als het verwijst
naar een van de energierichtlijnen of -verordeningen in `acts`, of als de Nederlandse titel een van de `title_words` bevat.
Zaken die in de eerste plaats over belastingen gaan (accijns, btw, energiebelasting) vallen af via `exclude_title`.
Die lijsten staan bij de bron `hvjeu` in `sources.json`. De databank bewaart van elke bron alles wat relevant is; er is geen maximum per bron. Een bron kan er een krijgen met `max_items` in `sources.json`.

## Civiele uitspraken

De bron `civiel` zoekt in alle civiele uitspraken op rechtspraak.nl sinds 2010 (open data, rechtsgebied civiel recht).
Van elke uitspraak wordt de volledige tekst gelezen (`scripts/civiel.py`). Een uitspraak telt als relevant als:

- de tekst verwijst naar energiewetgeving, zoals de Elektriciteitswet 1998, Gaswet, Energiewet, Mijnbouwwet, Warmtewet, Wet collectieve warmte,
  Wet weerbaarheid kritieke entiteiten, Drinkwaterwet of de netcodes (`LAWS`). Eén vermelding is genoeg. Afkortingen (Wcw, Mbw, E-wet, Ew)
  tellen mee als ze direct na een artikelnummer staan, zoals "art. 2 Wcw" (`ABBREVIATIONS`);
- de tekst een zoekwoord van Wintervlam noemt: BESS, batterijopslag, CCS, CCUS, CO2-opslag, gasopslag, SDE(++), maatwerksubsidie of warmtenet
  (`SEARCH_TERMS`). Eén vermelding is genoeg; afkortingen tellen alleen in hoofdletters;
- een energiebedrijf procespartij is, zoals een energieleverancier, netbeheerder of exploitant van een zonne- of windpark (`COMPANIES`);
- de samenvatting een energiebegrip noemt (ook "subsidie", als het over energie gaat), of de tekst er meerdere keren een noemt (`TERMS`).

Zaken over hennepteelt (`EXCLUDE`) vallen af. De relevante uitspraken staan per jaar in `data/civiel/`, met in `grond` en `toelichting` waarom ze erin staan (welke wet, partij of welk begrip).
Een energiebedrijf als partij telt alleen als de zaak ook over energie gaat, en niet in schuldsanerings-, arbeids- en familiezaken.
Huur- en VvE-zaken tellen niet mee op losse energiewoorden in de tekst.
Elke dag controleert de dagelijkse run de civiele uitspraken die sinds de vorige keer zijn gepubliceerd of gewijzigd (met twee dagen overlap),
en daarnaast alle civiele uitspraken met een uitspraakdatum in de laatste 60 dagen. Zo komt ook een uitspraak binnen die later in de zoekfunctie
van rechtspraak.nl verschijnt. Wat al gecontroleerd is, staat in `data/civiel/gecontroleerd.json` en wordt overgeslagen.
Mislukt het ophalen van een uitspraak, dan probeert de volgende run het opnieuw (`mislukt` in `data/civiel/stand.json`).
Wordt de selectie gewijzigd, zet dan `SELECTION` in `scripts/civiel.py` op de datum van de wijziging: de dagelijkse run controleert
dan alles in zijn zoekvensters opnieuw. Is de selectie ruimer geworden, doorzoek dan ook het archief opnieuw met de workflow
"Archief civiele uitspraken opbouwen" en modus `herzoek`. Na een nieuwe `SELECTION` begint die vanzelf opnieuw; welke maanden al zijn
doorzocht, staat in `herzocht` in de jaarbestanden.

Het archief is één keer opgebouwd met de workflow "Archief civiele uitspraken opbouwen". Die kan opnieuw, bijvoorbeeld om verder terug te gaan:
in GitHub naar **Actions**, links **Archief civiele uitspraken opbouwen**, rechts **Run workflow**, en bij Jaren bijvoorbeeld `[2018, 2017]`.
Dat duurt twee tot drie uur per jaar, omdat rechtspraak.nl één verzoek tegelijk vraagt.

Is de selectie in `scripts/civiel.py` strenger gemaakt, start dan **Selectie civiele uitspraken opnieuw toepassen** op dezelfde manier.
Die leest alleen de uitspraken die al in het archief staan opnieuw (ongeveer een kwartier). Een ruimere selectie vraagt een nieuwe opbouw van het archief.

## Filter op soort

Elke bron heeft in `sources.json` een `soort`: Rechtspraak, Toezichthouders of Beleid. Op de website kun je daarop filteren.

## Updatemails

`data/feed.xml` is een RSS-feed met de 60 publicaties die het laatst aan de databank zijn toegevoegd.
Een nieuwsbriefdienst kan daar automatisch periodieke mails van maken. Zo zet je dat aan:

1. Maak een account bij een nieuwsbriefdienst die mails maakt uit een RSS-feed (bijvoorbeeld Mailchimp, Brevo, Laposta of Buttondown).
2. Maak daar een automatische RSS-mail aan met als feed `https://bramvanderknaap.github.io/Energierecht-bronnen/data/feed.xml` en kies hoe vaak hij gaat (bijvoorbeeld wekelijks).
3. Kopieer het adres van de aanmeldpagina die de dienst je geeft.
4. Zet dat adres in `index.html` bij `data-aanmeld-url=""`. Daarna staat er onderaan de website een knop Aanmelden.

Aanmelden, afmelden en het bewaren van e-mailadressen regelt de nieuwsbriefdienst, niet deze website.

## Huisstijl

"Noordzeedaglicht", rustige versie: alleen een licht thema, een lichte Noordzeelucht met een stille lijntekening van zonnepark, windturbines en hoogspanning achter de kop, verder wit met donkerblauw voor tekst en knoppen. Geen animatie. Teksten blijven zakelijk en kort. Kleuren staan als variabelen bovenaan `style.css`.
