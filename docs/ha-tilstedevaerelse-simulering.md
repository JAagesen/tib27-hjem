# Tilstedeværelses-simulering, 16-12-2026

Automation `tilstedevaerelse_simulering` (automation.tilstedevaerelse_lad_som_om_der_er_nogen_hjemme), mode restart.

## Hvornår
- Alle ude: person.jan_bjerre_aagesen, person.miv og device_tracker.ella_tracker er alle andet end home/unknown/unavailable. Står én som ukendt, tæller det som hjemme, så simuleringen ikke starter ved fejl.
- Mørkt: IHC-skumringsrelæet binary_sensor.faelles_3963482 er on.
- Start: når relæet har meldt mørkt i 2 min, når en person/tracker har haft samme tilstand i 5 min (dvs. sidste person er gået), og når HA starter.
- Slut: når relæet har meldt lyst i 5 min og alle stadig er ude, slukkes alle simuleringslamper. Kommer nogen hjem, stopper simuleringen, og lyset bliver tændt (Jans valg).

## Lamper
- Aften og nat: stue (Luxo, klaver, røde lamper, pige, standerlampe, Verner 30 %), køkken (kokken_3994461, overskabe) og spisekarnap (3 lamper).
- Kun aften: Bjørneværelset (Hue 80 %) og Soveværelset (Hue 60 %).
- IHC-lamper tændes uden niveau, så de bruger deres eget niveau.

## Mønster
- Kl. 12–23: en tilfældig lampe skiftes hvert 4–15 min. Bjørneværelset og Soveværelset vælges 3 gange så ofte. Der er altid 2–6 lamper tændt.
- Efter kl. 23: Bjørneværelset og Soveværelset slukkes et ad gangen med 5–20 min imellem. Derefter tændes en ny lampe i stue/køkken/spisekarnap. 1–3 min senere slukkes en anden, så der er 1–2 tændt. Det gentages hvert 30–90 min.
- Logbogen skriver "Tilstedeværelse", når simuleringen starter, og når lamperne slukkes om morgenen.

## Erstatter
`automation.faelles_nar_ingen_er_hjemme_og_det_er_morkt` ("Tænd lys ved skumring når alle er ude") er slået fra.
"Home Alone" (Ella alene hjemme) er uændret. Den kører, når Ella er hjemme, og så kører simuleringen ikke.

## Pause, når nogen kommer forbi (16-12-2026)
- Ny timer-hjælper `timer.tilstedevaerelse_pause` (1 time).
- Ny automation `tilstedevaerelse_pause`. Når alle er ude, sættes timeren til 1 time ved:
  - PIR i Entré og gang (binary_sensor.entre_og_gang_3317850) går til on eller off. Timeren genstartes ved hver bevægelse og når PIR går i ro.
  - et tryk på en stue-tænd-tast (alle binary_sensor.stue_tryk_on_*: gangdør, fælles, søterrasse, klaver og fjernbetjening).
  - sensor.stue_scenarie_status skifter til TV, Nat eller Fuldt Lys.
- Simuleringen: når timeren går fra idle til active, genstartes automationen og stopper (lyset bliver, som det er). Start og loop kræver, at timeren er idle. Når timeren slutter (timer.finished), starter simuleringen igen, hvis alle stadig er ude og det er mørkt.
- Om morgenen slukkes simuleringslamperne kun, hvis timeren er idle, så lys, som de besøgende bruger, ikke slukkes.
- HA's egne tænd-kommandoer til stuelamper udløser ikke pausen, fordi den kun lytter på fysiske tryk og scenariestatus.

## Gennemgang og rettelser (16-12-2026)
1. Person-udløseren reagerede også på attributændringer (GPS-opdateringer fra Ella og telefonerne). Hver opdatering genstartede simuleringen og nulstillede de lange pauser om natten. Nu bruges `to: null`, så kun rigtige statusskift tæller.
2. Ny udløser `hjem` (en af de tre bliver home): simuleringen stopper straks i stedet for at vente på 5-min-reglen eller loopets næste runde.
3. Pause-udløserne har `not_from: unavailable/unknown`, så en genstart af HA eller IHC ikke starter en pause af sig selv.
4. Natten: valget af næste lampe falder tilbage til hele listen, hvis alle allerede er tændte. Ellers ville `random` på en tom liste stoppe automationen.
Kendt risiko: Lene spores kun via Wi-Fi (UniFi). Hvis hendes telefon falder af nettet, mens Jan og Ella er ude, kan simuleringen starte, mens hun er hjemme. PIR-pausen i gangen dæmper det. Med HA-appen på hendes telefon (GPS) vil det være mere sikkert.
