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
