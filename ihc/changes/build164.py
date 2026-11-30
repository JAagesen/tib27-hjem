"""v163 -> v164: gangen hænger ikke længere på Mellem (10 %) om dagen.

PIR-blokkens statuskontrol regner lavt natlys som "slukket":
  - status <> Slukket og Lys niveau < X  -> status = Slukket (stopper efterløbet)
  - status = Slukket og Lys niveau > Y   -> Fremkald Sluk
v157 satte X=11 / Y=10, da natlys var 10 % og Mellem 20 %. I v162 kom Mellem
tilbage på 10 %, så Mellem blev regnet som slukket: efterløbet stoppede, men
lampen blev på 10 % hele dagen (set 30-11-2026: Lys niveau 10 %, efterløb 0,
Lys i Stue OFF, Skumring OFF).

Nu: natlys er 5 %, Mellem 10 %. Grænsen lægges imellem: X=6, Y=5.

Kør:  python ihc/changes/build164.py IND.vis UD.vis
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tib27_ihc import VisFile  # noqa: E402

THRESHOLDS = {"_0x35c413": ("10", "5"), "_0x35cf13": ("11", "6")}


def build(src: str, dst: str) -> None:
    v = VisFile.load(src)
    for id_, (o, n) in THRESHOLDS.items():
        t = v.text
        i = t.find(f'id="{id_}"')
        s, e = t.rfind("<", 0, i), t.find(">", i) + 1
        el = t[s:e]
        assert f'inivalue="{o}"' in el, el
        v.replace_once(el, re.sub(rf'\binivalue="{o}"', f'inivalue="{n}"', el))
    v.save(dst)
    print(f"skrevet {dst}: statusgrænser <11/>10 -> <6/>5")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
