# v170: køkkenets første tryk og PIR i hyttehaven, 12-12-2026

Bygget på controllerdumpet 12-12 (`TIB27_169b_dump_fra_controller.vis`, svarer til v169) med `ihc/changes/build170.py`. Verify: KLAR. Markise-flagene er ikke rørt.

## Køkken (Styring af Lys i Køkken)
- Indstillingen "Kort tryk tænder lys på" står på "Niveau oprettet i linken", så et kort tryk, når lyset er slukket, fremkalder scenen "Regulering". Den stod på 100 % for begge dæmpere.
- Nu sættes "Regulering" til stuens Dag-niveauer: PH-lamper over køkkenbord 53 % og LED under overskabe 80 % (rampe 1 s).
- Kort tryk, mens lyset er tændt, giver stadig "Fuldt lys (100%)".
- Scene-linkene har fået nye id'er (_0x85c34c, _0x85c44c), så controlleren ikke beholder de gamle 100 %.
- Ændres Dag senere, følger køkkenet ikke automatisk med. build170 læser Dag-niveauerne, når filen bygges.

## Hyttehaven (1.4.02.a. PIR styring, _0x745328)
- Ny scene "Scenarie tænd PIR (80 %)" (_0x85c54a) på LED Dimmer Hyttehaven (kanal 2), 80 % med rampe 1 s. Den fremkaldes af PIR-programmets Tænd-del, som kun kører, når lyset er slukket.
- Kontakterne (Tænd/Kip) bruger "Scenarie tænd", som er sat til 100 % med rampe 1 s og nyt id (_0x85c84c). Dumpet viste, at controlleren havde 80 % og rampe 0 på den.

## Afprøvning efter upload
1. Køkken slukket: tryk tænd → PH ca. 53 % og overskabe ca. 80 %. Tryk igen → 100 %.
2. Hyttehaven slukket og mørkt: gå forbi PIR → 80 %.
3. Hyttehaven slukket: tænd på kontakten → 100 %. Bevægelse bagefter → bliver på 100 %.
4. Genstart HA efter upload.
