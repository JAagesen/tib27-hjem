"""v168 -> v169: Højt niveau i gangen tænder blødt (rampe 0 -> 2000 ms).

Fra Lav sprang gangen direkte op på højt, når blokken troede, lampen var slukket,
og derfor brugte "Højt niveau" (rampe 0) i stedet for "Højt niveau blødt" (8 s).
Jan satte rampen til 2 s online i controlleren 2-12-2026; filen følger med, så de
passer ved næste upload.

Kør:  python ihc/changes/build169.py IND.vis UD.vis
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tib27_ihc import VisFile  # noqa: E402

HOEJT = "_0x85254c"


def build(src: str, dst: str) -> None:
    v = VisFile.load(src)
    t = v.text
    i = t.find(f'id="{HOEJT}"')
    s, e = t.rfind("<", 0, i), t.find(">", i) + 1
    el = t[s:e]
    assert "ramptime_ms" not in el and 'dimming_value="50"' in el, el
    v.replace_once(el, el.replace('dimming_value="50"', 'dimming_value="50" ramptime_ms="2000"'))
    v.save(dst)
    print(f"skrevet {dst}: Højt niveau rampe 0 -> 2000 ms")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
