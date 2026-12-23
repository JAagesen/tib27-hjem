# Soveværelset kl. 9: sluk ikke, når Lene er hjemme (9-12-2026)

Automationen `automation.lights_off_at_9_in_sovevaerelset` (id 1734349748151) slukker light.le_klint_1, light.le_klint_2 og light.lille_lampe kl. 09:00 på hverdage.

Ny betingelse: den kører ikke, når person.miv er `home`. Lenes status kommer fra hendes telefon på Wi-Fi via UniFi. Har telefonen været væk fra nettet et stykke tid, kan hun stå som ude, og så slukker lyset alligevel.

`automation.lights_out_at_9_if_no_ones_at_home` er ikke ændret. Den kører kun, når alle er ude.

## Stue, spisekarnap og køkken kl. 9 (23-12-2026)
Lyset slukkede kl. 9 den 23-12, selv om Lene var hjemme. Soveværelses-automationen gjorde det rigtige og sprang over (failed_conditions). Det var `automation.sluk_lys_i_stue_spisekarnap_og_kokken_kl_09_00_hverdage` (id 1789714044818), der slukkede. Den var lavet til at slukke "uanset om nogen er hjemme". Den har nu samme betingelse: den kører ikke, når person.miv er home.
NB: IHC v165 starter gangens efterløb, når stuen slukkes i dagslys. Er Lene hjemme, slukkes stuen ikke kl. 9, og gangen slukker så via PIR-efterløbet og HA's sikkerhedsnet som normalt.
