"""v166 (dump fra controlleren) -> v168: høj -> mellem -> lav -> sluk virker igen om dagen.

Erstatter v167 (som slukkede direkte fra mellem om dagen - ikke det ønskede forløb).

Forløbet efter stuen er slukket skal være høj -> mellem -> lav -> sluk (Jan, 1-12-2026).
Det gik i stå på lav: Lavt niveau er 5 %, og PIR-blokkens statuskontrol regnede
alt under 6 % som slukket natlys. Den satte status = Slukket, hvilket nulstiller
efterløbet, så sidste trin (sluk) aldrig kom, og lampen blev på 5 %.

Nu tæller 5 % som tændt: grænserne i statuskontrollen flyttes fra <6 / >5 til <5 / >4.
Natlyset (5 %) slukkes stadig af efterløbet som før.

Kør:  python ihc/changes/build168.py IND.vis UD.vis
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tib27_ihc import VisFile  # noqa: E402

THRESHOLDS = {"_0x35c413": ("5", "4"), "_0x35cf13": ("6", "5")}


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
    print(f"skrevet {dst}: statusgrænser <6/>5 -> <5/>4")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
