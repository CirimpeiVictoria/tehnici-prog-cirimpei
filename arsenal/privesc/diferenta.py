# -*- coding: utf-8 -*-
# Laborator 9: Colectii - Lucrarea B, ce e nou fata de un sistem curat
# Student: Cirimpei Victoria, SI-264
"""Compara SUID-urile de acum cu o instalare curata, prin diferenta de multimi.

Rulare (din radacina depozitului):  python -m arsenal.privesc.diferenta
"""
import os

from arsenal.privesc.enum import citeste_linii, nume, GTFO

START = os.path.join(os.path.dirname(os.path.abspath(__file__)), "start")


# ---------- B1. doua multimi ----------
def cai(fisier):
    """MULTIMEA cailor dintr-o captura (dublurile dispar)."""
    return set(citeste_linii(os.path.join(START, fisier)))


def main():
    baza = cai("baza_suid.txt")
    acum = cai("suid.txt")
    print("baza:", len(baza), " acum:", len(acum))

    # ---------- B2. diferenta: un singur operator ----------
    noi = acum - baza
    print(len(noi), "SUID noi fata de sistemul curat")
    for c in sorted(noi):
        print(" ", c)

    # ---------- B3. dict comprehension + filtru ----------
    risc = {nume(c): ("mare" if nume(c) in GTFO else "normal") for c in noi}
    print("risc:", dict(sorted(risc.items())))
    periculoase = [c for c in sorted(noi) if nume(c) in GTFO]
    print("periculoase NOI:", periculoase)


if __name__ == "__main__":
    main()
