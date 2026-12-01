# IHC-lamper: kontrol af kvittering — 1-12-2026

## Baggrund
Lamper i stue/spisekarnap reagerede nogle gange ikke (standerlampe, billedlys,
Verner). 1-12 blev gallerilampen over Morten Nielsen ikke slukket kl. 9, men HA
troede den var slukket.

## Sensorer
`configuration.yaml` har fået ti binære IHC-sensorer med lampernes egen
kvittering ("Lys indikering"): `binary_sensor.ind_…` for køkken PH, LED overskabe,
stue røde/pladespiller/standerlampe/klaver/pige og spisekarnap over bord/væg
mod sø/Morten. Sikkerhedskopi: `configuration.yaml.bak_20261201`.

## Automation `ihc_lampe_kvittering_kontrol`
- Når en lampe og dens kvittering har været uenige i 30 sek.: nyt forsøg som et
  lille ryk (1 % ved siden af og tilbage / 1 % og sluk), fordi IHC ikke sender
  samme værdi igen over radio.
- Stadig uenige efter 20 sek.: besked på telefonen og i HA.
- Testet 1-12: klaverlampe tændt 12:02:00 og slukket 12:02:55; kvitteringen fulgte
  med, og kontrollen kørte 30 sek. efter og fandt korrekt ingen fejl.

Verner (Hue) er ikke med: HA kender kun Hue's egen melding, og der er intet at
sammenligne med.
