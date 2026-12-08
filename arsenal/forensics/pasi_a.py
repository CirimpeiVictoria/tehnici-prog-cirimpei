# -*- coding: utf-8 -*-
# Laborator 10: verificarea pasilor A1-A2 si a generatorului optional
# Rulare: python -m arsenal.forensics.pasi_a
import os

from arsenal.forensics.amprente import tip, amprenta_fisier, amprente_lenes, scaneaza

PROBE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "probe")

# A1
print(tip(b"\x89PNG\r\n"), tip(b"%PDF-1.4"), tip(b"text"))
# A2
print(amprenta_fisier(os.path.join(PROBE, "imagine.png")))
# Optional: generatorul da aceleasi fise ca scaneaza(), una cate una
for fisa in amprente_lenes(PROBE):
    print(fisa["nume"], fisa["tip"])
print("generator == scaneaza:", list(amprente_lenes(PROBE)) == scaneaza(PROBE))
