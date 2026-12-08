# -*- coding: utf-8 -*-
# Laborator 9: B4 - test care prinde regresia (fara retea, date scrise de mana)
from arsenal.privesc.enum import nume, GTFO


def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}


def test_periculoase_dintre_cele_noi():
    acum = {"/usr/bin/passwd", "/usr/bin/find", "/bin/ls"}
    baza = {"/usr/bin/passwd"}
    noi = acum - baza
    assert [c for c in sorted(noi) if nume(c) in GTFO] == ["/usr/bin/find"]
