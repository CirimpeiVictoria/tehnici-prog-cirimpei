# -*- coding: utf-8 -*-
# Laborator 9: verificarea pasilor A1-A3 (ce trebuie sa apara pe ecran)
# Student: Cirimpei Victoria, SI-264
# Rulare: python -m arsenal.privesc.pasi_a
import os

from arsenal.privesc.enum import citeste_linii, nume, suid_constatari

START = os.path.join(os.path.dirname(os.path.abspath(__file__)), "start")

# A1: lista pastreaza tot, in ordine, inclusiv dublurile
cai = citeste_linii(os.path.join(START, "suid.txt"))
print("linii SUID:", len(cai))

# A2: multimea pastreaza fiecare nume o singura data
nume_unice = {nume(c) for c in cai}
print("SUID distincte:", len(nume_unice))

# A3: lista de dictionare + filtrul riscului mare
suid = suid_constatari(os.path.join(START, "suid.txt"))
mari = [c for c in suid if c["risc"] == "mare"]
print(len(suid), "SUID,", len(mari), "cu risc mare")
print(sorted(c["nume"] for c in mari))
