# Julelys i haven, 12-12-2026

- Stikket er et IKEA GRILLPLATS (Matter over Thread, firmware 1.4.12). Det er delt fra IKEA Home-appen/DIRIGERA til HA's Matter-integration.
- Enheden hedder "Julelys" og ligger i området Haven (garden). Vigtigste entiteter: switch.julelys og sensor.julelys_power. Resten hedder stadig grillplats_plug_* (spænding, strøm, Thread osv.).
- Automationen `julelys_skumring_daggry` (automation.julelys_i_haven_taend_ved_skumring_sluk_ved_daggry) tænder ved solnedgang og slukker ved solopgang. Når HA starter, sætter den stikket efter, om solen er oppe eller nede (sun.sun).
- Forsiden "Hjem": flisen "Julelys i haven" er tilføjet under Lys i huset.
