# UniFi-integrationen genopsat, 5-12-2026

Fra strømudfaldet 1-12 stod UniFi-integrationen i `setup_retry`. HA afviste routerens
selvsignerede certifikat (192.168.27.1:443, verify_ssl stod til). Da Jan prøvede at
omkonfigurere, virkede login, men flowet afbrød med "Previously configured UniFi
Network site can no longer be found". Derfor blev integrationen slettet (5-12 05:05)
og skal tilføjes forfra med "Verificer SSL-certifikat" slået fra.

## Tilpasninger, der skal sættes på igen bagefter
Entiteter:
- device_tracker.mivs_s22: navn "mobil", enhedsnavn "Lenes", område Mobile. Er favorit på forsiden.
- device_tracker.jans_s22: navn "Jans - S22+"
- sensor.samsung_the_frame_stuen_49_uptime: navn "TV Stuen"
- sensor.samsung_the_frame_sovevaerelse_43_uptime: navn "TV Soveværelse"
- switch.jan_s_s22: skjult

Enheder (navn / eget navn / område):
- Daikin Stue / – / Store Stue
- Tib 27 Dream Router / Dream Router / Dream Router
- The Frame Stuen / Samsung The Frame Stuen (49) / Store Stue
- Zucker / – / Store Stue
- Play-FI - Søterrassen / – / Store Stue
- Play-Fi - Nøddeterrassen / Nøddeterrasse / Store Stue
- The Frame Soveværelset / Samsung The Frame Soveværelse (43) / Soveværelse
- Jan's S22+ / Jan's S22+ / –
- Jan-s-Tab-S8-Ultra / Jan-s-Tab-S8-Ultra Decomissioned / –

Personer: person.miv bruger device_tracker.mivs_s22. person.jan_bjerre_aagesen bruger
jan_s_x1, sm_x906b, sealnb215 og jan_s_cell_phone.

## Genopsat 5-12 05:21
- Ny post 01M926FNDM1RDD22CHZ3HVD5CH er loaded; verify_ssl er slået fra.
- Enhedsnavne og områder er sat på igen. device_tracker.mivs_s22 hedder "Lenes mobil", står som home og er favorit på forsiden.
- Sletningen fjernede trackerne fra personerne. person.miv er nu koblet til device_tracker.mivs_s22 igen.
- Laptoppene har fået nye id'er: device_tracker.bjornevaerelse_jans_x1 og device_tracker.bjornevaerelse_jan_s_seal_laptop. De er sat på Jans person igen, sammen med sm_x906b og jan_s_cell_phone.
- Jans S22 på Wi-Fi hedder nu device_tracker.jan_s_s22 (MAC f0:cd:31:69:c8:cc, 192.168.27.149) og står som home. Den gamle device_tracker.jans_s22 med MAC 40:5e:f6:16:d8:e5 var en tilfældig MAC-adresse og kommer ikke igen.
- Ingen aktive automationer peger på manglende entiteter.
- Anden SEAL-laptop (slukket 5-12): SEALNB330 (b0:47:e9:db:e5:cf) samt Wi-Fi-kortet "Jan's SEAL Laptop" (a0:29:42:fa:ed:b7). De forventede id'er device_tracker.sealnb330 og device_tracker.jan_s_seal_laptop er sat på Jans person på forhånd. Tjek 7-12, om id'erne passede.
- 7-12: device_tracker.sealnb330 er dukket op med det forventede id og virker på Jans person (not_home ved tjekket). device_tracker.jan_s_seal_laptop (a0:29:42:fa:ed:b7) er ikke set endnu og bliver stående på personen, hvor den ikke gør skade.

## Network-dashboardet ryddet op, 7-12
- UniFi-indstillinger sat som før: båndbredde- og oppetidssensorer slået til, og 34 af de 52 gamle bloker-kontakter sat på igen. De sidste 18 MAC-adresser kender UniFi ikke længere.
- 126 UniFi-entiteter har fået deres gamle entity_id igen ud fra unique_id, så historik og kort virker igen. Personerne er rettet til, så de bruger de gamle id'er (Jan: jans_x1_2, sealnb215, sealnb330, jan_s_seal_laptop).
- Kortet "Jan-s-S22+": sm_s906b_* er skiftet til jan_s_cell_phone_*. De slåede-fra mobilsensorer er slået til i HA, men står som ukendt, indtil appen sender dem (Companion app → Administrer sensorer).
- Kortet "Nalles S8 Ultra": sm_x906b_* er skiftet til samsung_tab_s8_*.
- Kortet "Miv's Arbejds Lenovo": _2-id'erne er skiftet til de normale id'er. De findes først, når laptoppen kommer på nettet.
- dream_router_port_3/4_power_cycle står som unavailable, fordi portene ikke leverer PoE. dream_router_restart står som unknown, fordi knappen aldrig er trykket. Begge dele er normalt.
- Backup af dashboardet ligger i browserens localStorage under nøglen netcfg_backup_20261207.

## Laptop LUBLRG9U, 7-12
- Laptoppen har to netkort: Wi-Fi 84:c5:a6:05:88:8b (device_tracker.laptop_lublrg9u) og kabel/dock 80:6d:97:87:88:23 (device_tracker.lba_le_njan_3). Begge står som "ude", når laptoppen sover.
- Ny template-hjælper binary_sensor.laptop_lublrg9u "Laptop LUBLRG9U" (connectivity) er on, hvis et af netkortene er hjemme. Lavet i UI'et under Hjælpere, ikke i YAML.
- De to trackere er skjult. Ingen dashboards, personer eller automationer bruger dem.

## Jans hjemme/ude følger kun telefonen, 15-12-2026
- Jan stod som hjemme, selv om hans telefon var ude. Grunden var, at router-trackere (laptops) og Tab S8 (GPS, men ligger hjemme) tæller som hjemme, og router-trackeres "home" vinder over GPS' "not_home".
- person.jan_bjerre_aagesen bruger nu kun device_tracker.jan_s_cell_phone (appen, GPS) og device_tracker.jan_s_s22 (telefonen på Wi-Fi via UniFi).
- Fjernet fra personen: sm_x906b (Tab S8), jans_x1_2, sealnb215, sealnb330 og jan_s_seal_laptop. Trackerne findes stadig.
- Ingen aktive automationer bruger person.jan_bjerre_aagesen eller de fjernede trackere direkte.
