"""v166 (dump fra controlleren) -> v167: gangen slukker om dagen i stedet for at hænge på lav.

"Efterløb udløber" / "Stuelyset slukket: mellem trappes ned til lav": når stuen er
slukket og gangen står på Mellem, trappede den ned til Lavt niveau (5 %), undtagen
om aftenen før nat. Om dagen endte gangen derfor på 5 %. Statuskontrollen regner
5 % som natlys = slukket, stoppede efterløbet, og gangen blev hængende hele dagen
(30-11 og 1-12-2026).

Nu slukker gangen fra Mellem, når det er lyst ELLER før nat-tidspunktet. Kun når det
er mørkt og nat, trappes ned til lav som før.
Underprogrammet "Aften før nat: sluk i stedet for lav":
  før: HVIS alle (Skumring = ON, Nat-ur = OFF) -> sluk, ellers lav
  nu:  HVIS en af (Skumring = OFF, Nat-ur = OFF) -> sluk, ellers lav

Kør:  python ihc/changes/build167.py IND.vis UD.vis
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tib27_ihc import VisFile  # noqa: E402


def element(v: VisFile, id_: str) -> str:
    t = v.text
    i = t.find(f'id="{id_}"')
    assert i >= 0 and t.find(f'id="{id_}"', i + 1) < 0, id_
    return t[t.rfind("<", 0, i):t.find(">", i) + 1]


def build(src: str, dst: str) -> None:
    v = VisFile.load(src)
    sub = element(v, "_0x843d1f")
    v.replace_once(sub, sub.replace('name="Aften før nat: sluk i stedet for lav"',
                                    'name="Dag eller aften før nat: sluk i stedet for lav"')
                   .replace('note="Om aftenen, før nat-tidspunktet, slukker gangen direkte fra mellem i stedet for at trappe ned til lav."',
                            'note="Om dagen og om aftenen før nat-tidspunktet slukker gangen direkte fra mellem. Kun når det er mørkt og nat, trappes ned til lav (v167)."'))
    conds = element(v, "_0x843e65")
    assert "type=" not in conds
    v.replace_once(conds, conds[:-1] + ' type="or">')
    c = element(v, "_0x843fc9")
    assert 'method="_0xa"' in c and 'name="%P = ON"' in c
    v.replace_once(c, c.replace('name="%P = ON"', 'name="%P = OFF"')
                       .replace('note="Det er mørkt udenfor"', 'note="Det er lyst udenfor"')
                       .replace('method="_0xa"', 'method="_0x14"'))
    f = element(v, "_0x844566")
    v.replace_once(f, f.replace('note="Dag: trap ned til lav som hidtil"', 'note="Mørkt og nat: trap ned til lav"'))
    t = element(v, "_0x844166")
    v.replace_once(t, t.replace('note="Aften før nat: sluk"', 'note="Dag eller aften før nat: sluk"'))
    v.save(dst)
    print(f"skrevet {dst}")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
