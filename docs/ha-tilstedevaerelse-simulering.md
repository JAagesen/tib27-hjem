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
