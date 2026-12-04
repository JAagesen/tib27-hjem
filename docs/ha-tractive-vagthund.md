# Tractive vagthund — Ellas tracker, 4-12-2026

## Hvad skete
HA viste Ella "hjemme" med samme position (15 m fra huset, ±30 m) hver halve time
i ca. 21 timer, strømsparetilstand "til" og batteri 88 %. Tractive-appen viste
samtidig Ella hos farmor, online, 84 %. HA's forbindelse til Tractive var gået i
stå. En genindlæsning af integrationen løste det med det samme.

## Automation `automation.tractive_vagthund_ellas_tracker` (id `tractive_vagthund_ella`)
- Genindlæser Tractive-integrationen, når Ellas position (latitude eller longitude)
  ikke har ændret sig i 1 time. Gælder også i strømsparetilstand (Jans ønske).
- Højst én gang i timen; springer over, hvis trackeren er unavailable/unknown.
- Skriver i logbogen, hver gang den genindlæser.
- Når Ella faktisk ligger stille hjemme, giver det en harmløs genindlæsning ca. én
  gang i timen.

Strømsparetilstand slås til i Tractives strømsparezone (normalt hjemme-Wi-Fi), så
den betyder i praksis "hjemme" — men den kan også stå fast i HA, når data er gamle.
