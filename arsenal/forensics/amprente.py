# -*- coding: utf-8 -*-
# Laborator 10: with si pytest - Lucrarea A, unealta de forensics
# Student: Cirimpei Victoria, SI-264
"""Tipul fisierelor dupa magic bytes si amprenta SHA-256, cu with peste tot.

Rulare (din radacina depozitului):
    python -m arsenal.forensics.amprente arsenal/forensics/probe
"""
import argparse
import hashlib
import os

# semnatura de la inceputul fisierului -> tipul lui
MAGIC = {b"\x89PNG": "PNG", b"%PDF": "PDF", b"PK\x03\x04": "ZIP"}


# ---------- A1. tipul dupa magic bytes ----------
def tip(head):
    """Tipul fisierului dupa primii octeti, sau "necunoscut"."""
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"          # DUPA bucla: abia dupa ce am verificat toate semnaturile


# ---------- A2. amprenta unui fisier ----------
def amprenta_fisier(cale):
    """Fisa unui fisier: nume, tip si primele 16 caractere din SHA-256."""
    with open(cale, "rb") as f:  # "rb" = octeti; with inchide fisierul singur, si la eroare
        date = f.read()
    return {"nume": os.path.basename(cale),
            "tip": tip(date[:8]),
            "sha256": hashlib.sha256(date).hexdigest()[:16]}


# ---------- A3. scanarea folderului ----------
def scaneaza(folder):
    """Lista fiselor pentru toate fisierele din folder, in ordine alfabetica."""
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez


# ---------- Optional: generator cu yield ----------
def amprente_lenes(folder):
    """Ca scaneaza(), dar produce fisele una cate una, la cerere (nu tine tot in memorie)."""
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            yield amprenta_fisier(cale)


def main():
    p = argparse.ArgumentParser(description="Tip dupa magic bytes si amprenta SHA-256 (Lab 10)")
    p.add_argument("folder", help="folderul cu fisierele de examinat")
    a = p.parse_args()
    for fisa in scaneaza(a.folder):
        print(f"{fisa['nume']:14} {fisa['tip']:11} {fisa['sha256']}")


if __name__ == "__main__":
    main()
