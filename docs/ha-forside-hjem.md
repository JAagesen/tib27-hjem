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
- 15-12: Termometer i Bjørneværelset (IKEA TIMMERFLOTTE via DIRIGERA/Matter). Enheden hedder "Termometer Bjørneværelset" og har entiteterne sensor.termometer_bjornevaerelset_temperature, _humidity og _battery. Under "Varme pr. rum" på Hjem er der to nye fliser, "Bjørneværelse temperatur" og "Bjørneværelse luftfugtighed", placeret efter radiatoren. Mill-radiatoren måler 21 °C, mens termometret måler 23,6 °C.
- 15-12: Termometer i Ellas værelse (TIMMERFLOTTE). Det var lagt i Bryggers og hed "Termometer hos Ella". Det hedder nu "Termometer Ellas værelse" og ligger i området Ella. Entiteterne er sensor.termometer_ellas_vaerelse_temperature, _humidity og _battery. Fliserne står under Varme pr. rum efter radiatoren i Ellas værelse. Radiatoren måler 20,1 °C, mens termometret måler 23,9 °C.
- 15-12: Området "Bryggers" (area_id bryggers) er omdøbt til "Ellas værelse", fordi det er samme rum. Termometret er flyttet tilbage dertil og sat som rummets temperatur- og fugtsensor. light.lys_bryggers hedder nu "Lys Ellas værelse", og flisen på Hjem hedder "Ellas værelse". Området "Ella" (hunden: Ella Hund og automation.home_alone) er ikke ændret.
- 15-12: Termometer i Lillestue (TIMMERFLOTTE). Enheden hedder "Termometer Lillestue", og entiteterne er sensor.termometer_lillestue_temperature, _humidity og _battery. Fliserne står efter radiatoren i Lillestue. Termometrene er sat som rummenes temperatur- og fugtsensor i Lillestue, Bjørneværelse og Ellas værelse. Radiatoren i Lillestue måler 22 °C, mens termometret måler 24,5 °C.
- 15-12: Termometer i Hytten (TIMMERFLOTTE). Enheden hedder "Termometer Hytten", og entiteterne er sensor.termometer_hytten_temperature, _humidity og _battery. Det er sat som rummets sensor, og fliserne står efter Hytten 400 W. Ved opsætningen målte det 23,4 °C, mens hytte-radiatorerne målte 5–7 °C. Termometret var formentlig stadig inde i huset.
- 15-12: Termometer i Soveværelset (TIMMERFLOTTE). Enheden hedder "Termometer Soveværelset", og entiteterne er sensor.termometer_sovevaerelset_temperature, _humidity og _battery. Det er sat som rummets sensor, og fliserne står efter radiatoren i Soveværelset. Alle fem nye termometre er nu på: Bjørneværelse, Ellas værelse, Lillestue, Hytten og Soveværelset.
- 15-12: Dashboardet "Heat and Cooling" (heat-and-cooling) har fået kortet "Termometre pr. rum". Det er et grid med 2 kolonner og temperatur og fugt for Lillestue, Soveværelset, Bjørneværelset, Ellas værelse og Hytten, placeret efter "MILL Heat Varme". Backup af den gamle opsætning ligger i browserens localStorage under nøglen hc_backup_20261215.
- 15-12: Stuens TIMMERFLOTTE (sensor.timmerflotte_temp_hmd_sensor_temperature/_humidity, fra oktober) er sat som rummets sensor for Store Stue. Den står nu også øverst i "Termometre pr. rum" på Heat and Cooling og under "Varme pr. rum" på Hjem, efter radiatoren i stuen. Den stod allerede som "Stue" under Klima og energi og på Overview.
