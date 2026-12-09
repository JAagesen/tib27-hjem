# Soveværelset kl. 9: sluk ikke, når Lene er hjemme (9-12-2026)

Automationen `automation.lights_off_at_9_in_sovevaerelset` (id 1734349748151) slukker light.le_klint_1, light.le_klint_2 og light.lille_lampe kl. 09:00 på hverdage.

Ny betingelse: den kører ikke, når person.miv er `home`. Lenes status kommer fra hendes telefon på Wi-Fi via UniFi. Har telefonen været væk fra nettet et stykke tid, kan hun stå som ude, og så slukker lyset alligevel.

`automation.lights_out_at_9_if_no_ones_at_home` er ikke ændret. Den kører kun, når alle er ude.
