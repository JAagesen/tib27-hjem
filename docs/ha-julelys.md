# Julelys i haven, 12-12-2026

- Stikket er et IKEA GRILLPLATS (Matter over Thread, firmware 1.4.12). Det er delt fra IKEA Home-appen/DIRIGERA til HA's Matter-integration.
- Enheden hedder "Julelys" og ligger i området Haven (garden). Vigtigste entiteter: switch.julelys og sensor.julelys_power. Resten hedder stadig grillplats_plug_* (spænding, strøm, Thread osv.).
- Automationen `julelys_skumring_daggry` (automation.julelys_i_haven_taend_ved_skumring_sluk_ved_daggry) følger IHC's skumringsrelæ binary_sensor.faelles_3963482 ("Skumringsrelæ", IHC-id 3963482; on = mørkt). Stikket tænder, når relæet har meldt on i 2 minutter, og slukker, når det har meldt off i 2 minutter. Når HA starter, sættes stikket efter relæet. Er relæet utilgængeligt, bruges solen (sun.sun).
- I dagene 9.–12.12. skiftede relæet til mørkt omkring kl. 15:54–16:05 og til lyst omkring kl. 07:56–08:24.
- Forsiden "Hjem": flisen "Julelys i haven" er tilføjet under Lys i huset.

## Julelys i forhaven, 13-12-2026
- Endnu et GRILLPLATS (firmware 1.4.6, opdatering til 1.4.12 tilgængelig). Det er parret i IKEA-appen og delt til HA.
- Enheden hedder "Julelys i forhaven" og ligger i området Haven. Entiteter: switch.julelys_forhaven og sensor.julelys_forhaven_power. Resten hedder grillplats_plug_*_2.
- Styres af samme automation, som nu tænder og slukker begge stik (omdøbt til "Julelys i haven og forhaven ..."). Flise "Julelys i forhaven" er tilføjet på forsiden.

## Sluk 1 time efter lyst, 14-12-2026
- Sluk-udløseren kræver nu, at skumringsrelæet har meldt lyst (off) i 1 time i træk, i stedet for 2 min. Melder relæet mørkt igen inden for timen, slukkes der ikke.
- Ved HA-start slukkes stikkene kun, hvis relæet har været off i mindst 1 time. Ellers bliver de, som de er.
- Ændringen gælder fra næste morgen. I dag (14-12) var stikkene allerede slukket kl. 07:58 efter den gamle regel.

## Lounge lys, 15-12-2026
- Tredje GRILLPLATS (firmware 1.4.6, opdatering til 1.4.12 tilgængelig). Enheden hedder "Lounge lys" og ligger i området Haven. Entiteter: switch.lounge_lys og sensor.lounge_lys_power.
- Styres af samme automation, omdøbt til "Haven: julelys og lounge lys – tænd ved skumring, sluk 1 time efter lyst" (id julelys_skumring_daggry).
- Forsiden: flisen "Lounge lys" ligger i sektionen Haven.

## Lys over dør, 15-12-2026
- Fjerde GRILLPLATS. Enheden hedder "Lys over dør" (Jan havde navngivet den "Lys over dør plug ") og ligger i området Haven. Entiteter: switch.lys_over_dor og sensor.lys_over_dor_power.
- Styres af samme automation, nu omdøbt til "Haven: julelys, lounge lys og lys over dør – ...". Flise "Lys over dør" er tilføjet i Haven på forsiden.
