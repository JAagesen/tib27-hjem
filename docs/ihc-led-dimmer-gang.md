# Ny LED-dimmer i gangen — v153, 15-11-2026

Kombidimmeren i gangen ("Kombi dimmer 4 tast", I det Magiske skab) skiftes til en
**LK IHC LED Dimmer 2 kanaler** (RS485), samme type som den i det frostfri
(køkken / hyttehaven), men en ny enhed.

## Fase 1 — oprettet (v153)
Den nye dimmer ligger i "Entre og Gang" lige under kombidimmeren. Kanal 1,
"LED Dimmer Loftslys gang", har fået alt fra kombidimmerens dimmer-del:

- Indstillinger: min 5 %, max 100 %, fade op 5000 ms, fade ned 10000 ms,
  reguleringstid 10000 ms. (Load mode "rc" findes ikke på LED-dimmeren.)
- Alle 14 scenarier med samme niveau og rampe: Kombidimmer (dag&Nat) ×3,
  PIR-styringen i gangen ×10, Sluk Alt ×1. Hver scene har nu to scenarie-links,
  ét til hver dimmer.
- Lys niveau → PIR-styringens input "Lys niveau".
- Lys indikering → Kombidimmer-blokkens input "Lys indikering".

Kanal 2 er oprettet ledig. Serienummeret er tomt. `channel_id` er sat til
`_0x82`/`_0x83`, fordi frostfri-enheden bruger `_0x80`/`_0x81`.

Den gamle kombidimmer er urørt. Indtil den slettes, styres begge parallelt.

`verify`: KLAR. 18 ændrede områder i diff mod v152.
`ihc/changes/build153.py` genskaber filen fra v152.

## Fase 2 — når den nye er tilsluttet
1. Link dimmeren i IHC Visual: Controller → Link/test LK IHC Wireless
   produkter & Bus produkter → Link. Hold begge knapper på dimmeren inde, til
   de blinker (ca. 3 s), og tryk så på én af dem inden for 30 s. Linkningen
   udfylder serienummer og adresse; de skal ikke tastes.
2. Slet kombidimmeren. Dens scenarie-links og links forsvinder med den;
   den nye dimmers links bliver.
3. Kombidimmerens fire tryk forsvinder med den. Det er bevidst: de skal
   ikke erstattes, for gangen styres allerede fra rigeligt med andre tryk
   (Jan, 15-11-2026).

## Kombidimmeren ude af drift — v154, 16-11-2026
Kombidimmeren er ikke slettet, men alle dens forbindelser er fjernet: 14
scenarie-par, Lys niveau, Lys indikering og de fire tryk. Noten siger
"UDE AF DRIFT". Den nye LED-dimmer har stadig alle 14 scenarier og begge links.
Kombidimmer-blokkens input "Reguler scenarie op" har nu intet tryk. Det kom
kun fra kombidimmeren. De andre input har stadig deres øvrige tryk.

`verify`: KLAR. `ihc/changes/build154.py` genskaber filen fra v153.
Slettes kombidimmeren senere i IHC Visual, ændrer det intet funktionelt.

## Fra LK's vejledning (820B1250), 16-11-2026
- Kræver controller-firmware 03.03.xx+ og IHC Visual 03.04.xx+ (som frostfri-dimmeren).
- 24 V og RS485 (+/−) i bunden, 230 V i toppen; 230 V-terminalen skal vende op.
- RS485-bussen skal termineres i enden: SMS-modem sidst, ellers ca. 120 Ω.
  Bliver den nye dimmer sidst på bussen, skal termineringen flyttes hertil.
  Skærm til 0 V ved kabel over 10 m.
- Fabriksindstilling for minimum er 22 %; v153 bruger 5 % som kombidimmeren.
  Natscenerne beder om 1 %. Test at LED'erne lyser stabilt på laveste niveau.
- Belastningskarakteristik: Auto / RC / RL LED. v153 står på standard (auto);
  kombidimmeren stod på RC.
- Knap 1 og 2 på fronten kan tænde, slukke og dæmpe hver kanal lokalt.

## Linket og i drift — v155/v156, 16-11-2026
- v155: dimmeren linket (serienummer PL1927000343), gemt af IHC Visual.
  Tasterne virkede først, da v155 var uploadet.
- PIR i natdrift satte 1 %, men LED'erne lyste ikke ved minimum 5 %.
  Ved 10 % lyser de. v156 sætter minimum til 10 % på kanal 1
  (`ihc/changes/build156.py`).
- v156 hjalp ikke: LED-dimmeren bruger ikke minimum som gulv for scenerne;
  1 % forbliver 1 % og lyser ikke.
- v157: scenerne på kanal 1 hævet — Nat, Sluk Alt, Lavt niveau, Nat nedtoning
  1 % → 10 %, Mellem 10 % → 20 %. PIR-blokkens statustærskler for "natlys =
  slukket" flyttet fra <5/>4 til <11/>10 (`ihc/changes/build157.py`).
- NB: NAT-tasterne i soveværelset sætter også nat-uret (blok "Styring af
  Natfunktion på PIR") til nat frem til 07:45. Kun DAG i soveværelset
  nulstiller det. Det fik gangen til at blive i natdrift under test kl. 18:30.

## I drift — v162, 19-11-2026
Controlleren kører `TIB27_162_hoej_55.vis` (gemt af Jan i IHC Visual).
Gangen: Høj/Dag/Regulering 55 %, Mellem 10 %, Lav/Nat/Nat-nedtoning 5 %
(Lav rampe 0 ms), Sluk Alt 1 %, minimum 5 %, soft tænd 200 ms.
Efter hver upload til controlleren skal Home Assistant genstartes.

## Gangen hang på 10 % om dagen — v164/v165, 30-11 og 1-12-2026
- v164: statuskontrollens grænse for "natlys = slukket" flyttet fra <11/>10 til
  <6/>5, så Mellem (10 %) ikke regnes som slukket.
- v165: når stuen slukkes i dagslys (kl. 9 af HA), gjorde blokken ingenting.
  Nu startes efterløbet (3 min), hvis PIR er i ro, og gangen slukker.
- v166: dump fra controlleren 1-12. Som v165, men Høj/Dag/Regulering/Manuel/Høj
  blødt = 50 % (sat i controlleren) og Sluk Alt = 0 %.
- v167: den egentlige årsag til at gangen hang om dagen. Fra Mellem trappede den
  ned til Lav (5 %) om dagen ("Dag: trap ned til lav som hidtil"); 5 % regnes som
  slukket natlys, så efterløbet stoppede og lampen blev på 5 %. Nu slukker den fra
  Mellem, når det er lyst eller før nat; kun mørkt + nat trapper ned til lav.
  Forløb om dagen: Høj → (3 min) Mellem → (3 min) sluk.
- v168 (erstatter v167): forløbet skal være høj → mellem → lav → sluk (Jan). Det gik
  i stå på lav (5 %), fordi statuskontrollen regnede <6 % som slukket og nulstillede
  efterløbet. Grænserne er nu <5/>4, så 5 % tæller som tændt og efterløbet kører
  videre til sluk. Bygget på v166-dumpet. **v167 skal ikke bruges.**

## Sikkerhedsnet i HA — 1-12-2026
`automation.gangen_sikkerhedsnet_sluk_nar_der_ikke_er_nogen` (id `gang_sikkerhedsnet_sluk`):
slukker gangen, når stuen er "Slukket", PIR har været i ro i 10 min, og lyset stadig
er tændt (tjekker også hvert 5. min). Testet 15:39: gangen slukkede.
Lavet fordi gangen stadig ikke slukkede efter v168. Den egentlige årsag i IHC-blokken
er endnu ikke fundet.
