# Automatisk genstart efter IHC-upload og automatiske opdateringer — 30-11-2026

## IHC vagthund (`automation.ihc_vagthund_hjerteslag`)
IHC kipper flaget `binary_sensor.ha_hjerteslag` (ressource 8588042) hvert 2:30.
Når der uploades nyt program til controlleren, mister HA's IHC-integration sine
opdateringer. Vagthunden genstarter HA, når hjerteslaget har stået stille i
**6 minutter** (før 15). Højst én genstart i timen. Så er det ikke længere
nødvendigt at genstarte HA i hånden efter upload: det sker af sig selv efter
6–7 minutter.

## Opdateringer (`automation.opdater_home_assistant_automatisk_sondag_nat`)
Hver søndag:
- 04:00 alle add-ons med en ventende opdatering (backup først)
- 04:30 Home Assistant Core, men ikke `.0`-udgaver (backup først)
- 05:15 Home Assistant OS (backup først; HA genstarter)

Supervisor opdaterer sig selv. Enhedsfirmware (Matter, Hue m.fl.) opdateres
ikke automatisk. Besked til Jans telefon før hver opdatering.

Den gamle "Opdater Home Assistant automatisk – første søndag i måneden"
(kun Core, månedligt) er slået fra, ikke slettet.
