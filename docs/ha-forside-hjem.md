# Ny forside "Hjem", 8-12-2026

Dashboardet `dashboard-hjem` (sidebjælken: Hjem, mdi:home-heart) er en sektionsvisning med 3 kolonner, lavet kun med indbyggede kort (ingen HACS). Overview er ikke ændret.

Sektioner:
- Hvem er hjemme: person.jan_bjerre_aagesen (Jan), person.miv (Lene), device_tracker.ella_tracker (Ella) og sensor.ella_hund_tracker_battery.
- Klima og energi: weather.forecast_home (dagsprognose), Stue-temperatur (timmerflotte-sensoren), climate.daikin_stue med måltemperatur, sensor.energi_data_service (strømpris) og Watts Live (forbrug nu).
- Lys i huset: tryk tænder/slukker, tryk og hold åbner detaljer.
- Varme pr. rum: Mill-radiatorerne (stue, lillestue, soveværelse, Bjørneværelse, Ellas værelse, hytten 700/400 W).

Nye lysgrupper (Hjælpere → Gruppe, lys):
- light.lys_store_stue: 6 IHC store_stue_* + light.stue (Hue)
- light.lys_kokken: 4 IHC kokken_* + faelles_4009053 (under overskabe)
- light.lys_lillestue: lillestue_205149, lillestue_201821, light.lillestue (Hue)
- light.lys_spisekarnap: 3 IHC spisekarnap_*
- light.lys_hytten_og_hyttehaven: faelles_4013405, hytten_8125534, hytten_8165214
- light.lys_bryggers: light.light_1/light_2 (Matter Le Klint). Har været unavailable.

Bevidst udeladt:
- light.slukalt og light.taend_alt er IHC-udløsere (Sluk Alt dækker hele huset).
- UniFi-LED'er.
- Gangens LED-dimmer-kanaler. Entré og gang bruger kun light.entre_og_gang_91997, så PIR-logikken ikke forstyrres.

Soveværelse og Bjørneværelse bruger Hues egne rumgrupper.

## Ændringer 13-12-2026
- Ny sektion "Haven" efter "Lys i huset". Den har Julelys i haven (switch.julelys), Julelys i forhaven (switch.julelys_forhaven) og Hytten og hyttehaven (light.lys_hytten_og_hyttehaven), som er flyttet fra Lys i huset.
- Området "Garden" er omdøbt til "Haven" (area_id er stadig garden).
- Daikins udetemperatur (sensor.daikin_stue_outside_temperature) er nu med på Hjem: som mærke "Ude" øverst og som flisen "Ude (Daikin)" under Klima og energi. Den er også lagt i Overviews favoritter, lige efter stuetemperaturen.
- Overview: favoritten viser nu template-hjælperen sensor.udendors_temperatur ("Udendørs", kopi af Daikins udetemperatur, uden enhed), så der står "Udendørs" og ikke "Daikin Stue Udendørs temperatur". Den står lige efter stuetemperaturen.
