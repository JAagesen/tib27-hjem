"""v164 -> v165: gangen slukker, når stuen slukkes i dagslys.

"Sæt Ganglys i forhold til lys i stue": når stuelyset slukkes, og det er lyst
(Skumring OFF), gjorde blokken ingenting ("Dagslys: ganglyset og efterløbet
røres ikke"). Stod gangen på Mellem uden et kørende efterløb - som den gør,
når stuen har været tændt om morgenen - blev den på 10 % resten af dagen
(set 30-11 og 1-12-2026 efter at stuen slukkes kl. 9).

Nu: i dagslys, hvis PIR er i ro, startes efterløbet (Efterløb dag/aften, 3 min).
Når det udløber, slukker "Sluk ifm. trin sluk" gangen (Lys i Stue OFF, ikke natdrift).
Er PIR aktiv, sker det som før, når PIR går i ro.

Kør:  python ihc/changes/build165.py IND.vis UD.vis
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tib27_ihc import IdAllocator, VisFile  # noqa: E402

N = "\r\n"
EMPTY = ('<actions id="_0x820766" name="Kommandoer ved betingelser falske" icon="_0x8" '
         'note="Dagslys: ganglyset og efterløbet røres ikke"/>')
PIR, EFTERLOEB, T_DAG = "_0x32ca11", "_0x32d210", "_0x32da17"


def build(src: str, dst: str) -> None:
    v = VisFile.load(src)
    a = IdAllocator(v)
    t = v.text
    i = t.find(EMPTY)
    assert i >= 0 and t.find(EMPTY, i + 1) < 0
    ind = t[t.rfind(N, 0, i) + 2:i]
    sub, conds, cond, acts, a1, a2 = (a.next(x) for x in
        ("program_sub", "conditions", "condition", "actions", "action", "action"))
    p = ind
    xml = N.join([
        f'{p}<actions id="_0x820766" name="Kommandoer ved betingelser falske" icon="_0x8" note="Dagslys: start efterløbet, så gangen slukker">',
        f'{p}   <program_sub id="{sub}" name="Dagslys: start efterløb, hvis gangen er tom" icon="_0x7">',
        f'{p}      <conditions id="{conds}" name="Betingelser" icon="_0x16" note="Gruppering af betingelser til logisk test">',
        f'{p}         <condition id="{cond}" name="%P = OFF" icon="_0x1a" note="PIR er i ro" link1="{PIR}" method="_0x14"/>',
        f'{p}      </conditions>',
        f'{p}      <actions id="{acts}" name="Kommandoer ved betingelser sande" icon="_0x8" note="Efterløbet slukker gangen, når det udløber" type="_0x1">',
        f'{p}         <action id="{a1}" name="%P = %S" icon="_0x9" note="Efterløb dag/aften" link1="{EFTERLOEB}" link2="{T_DAG}" method="_0x1e"/>',
        f'{p}         <action id="{a2}" name="Aktiver nedtælling på %P" icon="_0x9" note="Starter efterløbet" link1="{EFTERLOEB}" method="_0xd2"/>',
        f'{p}      </actions>',
        f'{p}   </program_sub>',
        f'{p}</actions>'])
    v.replace_once(ind + EMPTY, xml)
    a.commit()
    v.save(dst)
    print(f"skrevet {dst}  last_unique_id=_0x{v.last_unique_id:x}")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
