"""v169 (eller frisk dump) -> v170: køkkenets første tryk og PIR-lys i hyttehaven.

1. Køkkenet ("Styring af Lys i Køkken"): et kort tryk på tænd, når lyset er
   slukket, fremkalder scenen "Regulering". Den stod på 100 % på begge dæmpere,
   så første og andet tryk gav det samme. Nu får "Regulering" samme niveauer
   som stuens Dag-scene (læses fra filen: PH over køkkenbord og LED under
   overskabe). Et nyt tryk, mens lyset er tændt, giver stadig "Fuldt lys (100%)".
   De to scene-links får nye id'er, så controlleren ikke beholder de gamle
   niveauer fra driften.

2. Hyttehaven ("1.4.02.a. PIR styring"): PIR tændte med "Scenarie tænd" (100 %),
   den samme scene som kontakterne. Nu har PIR sin egen scene,
   "Scenarie tænd PIR (80 %)", på LED-dæmperen i hyttehaven. Kontakterne (Tænd
   og Kip) bruger fortsat "Scenarie tænd", som sættes til 100 % med nyt id
   (dumpet 12-12 viste 80 % i controlleren). PIR fremkalder kun scenen,
   når lyset er slukket (blokkens eksisterende betingelse), så manuelt tændt
   lys på 100 % ikke dæmpes ned af PIR.

Kør:  python ihc/changes/build170.py IND.vis UD.vis
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tib27_ihc import IdAllocator, VisFile  # noqa: E402

N = "\r\n"

# Køkken: "Regulering"-scenens links (scene_dimmer) og de tilsvarende i Dag
KOK_PH_OLD, KOK_PH_LINK = "_0x62cb4c", "_0x62cc4b"
KOK_LED_OLD, KOK_LED_LINK = "_0x63ae4c", "_0x63af4b"
DAG_PH, DAG_LED = "_0x54344c", "_0x50264c"
KOK_SETTING = "_0x62050f"          # Kort tryk tænder lys på
NIVEAU_I_LINK = "_0xb8d48"

# Hyttehaven
HYT_SCENE_TAEND = "_0x746b4a"
HYT_SCENE_SLUK = "_0x746c4a"
HYT_PIR_RECALL = "_0x749aca"       # "Fremkald Scenarie tænd" i PIR > Tænd
HYT_DIMMER_TAEND = "_0x759a4c"     # scene_dimmer for Scenarie tænd på hyttehave-dæmperen
HYT_PIR_LEVEL, HYT_PIR_RAMP = 80, 1000


def element(t: str, id_: str) -> tuple[int, int, str]:
    i = t.find(f'id="{id_}"')
    assert i >= 0, id_
    s = t.rfind("<", 0, i)
    e = t.find(">", i) + 1
    return s, e, t[s:e]


def attr(el: str, name: str, default: str = "0") -> str:
    m = re.search(rf'\b{name}="([^"]*)"', el)
    return m.group(1) if m else default


def build(src: str, dst: str) -> None:
    v = VisFile.load(src)
    a = IdAllocator(v)

    # --- 1. Køkken ---
    t = v.text
    setting = element(t, KOK_SETTING)[2]
    print("Kort tryk tænder lys på:", "Niveau oprettet i linken" if NIVEAU_I_LINK in setting else setting)
    for old, link, dag in ((KOK_PH_OLD, KOK_PH_LINK, DAG_PH), (KOK_LED_OLD, KOK_LED_LINK, DAG_LED)):
        t = v.text
        lvl = attr(element(t, dag)[2], "dimming_value")
        el = element(t, old)[2]
        assert f'link="{link}"' in el, el
        new = a.next(0x4c)
        ramp = attr(el, "ramptime_ms")
        new_el = (f'<scene_dimmer id="{new}" name="Scenarie link" dimming_value="{lvl}"'
                  + (f' ramptime_ms="{ramp}"' if ramp != "0" else "") + f' link="{link}"/>')
        v.replace_once(el, new_el)
        sl = element(v.text, link)[2]
        v.replace_once(sl, sl.replace(f'link="{old}"', f'link="{new}"'))
        print(f"køkken {old} -> {new}: {attr(el, 'dimming_value')} % -> {lvl} % (rampe {ramp} ms)")

    # --- 2. Hyttehaven ---
    scene_id, link_id, sd_id = a.next(0x4a), a.next(0x4b), a.next(0x4c)
    t = v.text
    s, e, sluk_open = element(t, HYT_SCENE_SLUK)
    ind = t[t.rfind(N, 0, s) + 2:s]
    new_scene = N.join([
        f'{ind}<resource_scene id="{scene_id}" name="Scenarie tænd PIR (80 %)" note="Fremkaldes af PIR, når lyset er slukket. Kontakterne bruger Scenarie tænd (100 %).">',
        f'{ind}   <scene_link id="{link_id}" name="Scenarie link" icon="_0x47" link="{sd_id}"/>',
        f'{ind}</resource_scene>',
        ""])
    v.replace_once(ind + sluk_open, new_scene + ind + sluk_open)

    t = v.text
    s, e, sd = element(t, HYT_DIMMER_TAEND)
    ind = t[t.rfind(N, 0, s) + 2:s]
    new_sd = f'<scene_dimmer id="{sd_id}" name="Scenarie link" dimming_value="{HYT_PIR_LEVEL}" ramptime_ms="{HYT_PIR_RAMP}" link="{link_id}"/>'
    v.replace_once(sd + N, sd + N + ind + new_sd + N)

    act = element(v.text, HYT_PIR_RECALL)[2]
    assert f'link1="{HYT_SCENE_TAEND}"' in act, act
    v.replace_once(act, act.replace(f'link1="{HYT_SCENE_TAEND}"', f'link1="{scene_id}"'))
    print(f"hyttehaven: PIR fremkalder nu {scene_id} ({HYT_PIR_LEVEL} %, {HYT_PIR_RAMP} ms)")

    # Kontakternes "Scenarie tænd": 100 % med nyt id. Dumpet 12-12 viste 80 % / 0 ms
    # i controlleren; med samme id ville controlleren beholde de 80 %.
    t = v.text
    sd = element(t, HYT_DIMMER_TAEND)[2]
    link = attr(sd, "link")
    new = a.next(0x4c)
    v.replace_once(sd, f'<scene_dimmer id="{new}" name="Scenarie link" dimming_value="100" ramptime_ms="1000" link="{link}"/>')
    sl = element(v.text, link)[2]
    v.replace_once(sl, sl.replace(f'link="{HYT_DIMMER_TAEND}"', f'link="{new}"'))
    print(f"hyttehaven: kontakternes Scenarie tænd {HYT_DIMMER_TAEND} -> {new}: "
          f"{attr(sd, 'dimming_value')} % -> 100 % (rampe 1000 ms)")

    a.commit()
    v.save(dst)
    print(f"skrevet {dst}  last_unique_id=_0x{v.last_unique_id:x}")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
