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
