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
- jan_s_x1 og sealnb215 findes ikke længere og er ikke sat på igen. Jans person bruger sm_x906b og jan_s_cell_phone.
- device_tracker.jans_s22 og uptime-sensorerne er ikke kommet igen endnu (ny post: 387 entiteter mod 840 før).
- Ingen aktive automationer peger på manglende entiteter.
