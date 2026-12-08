# -*- coding: utf-8 -*-
# Laborator 9: Colectii - Lucrarea A, enumerare spre root
# Student: Cirimpei Victoria, SI-264
"""enum.py: citeste capturile (SUID, sudo, cron), le aseaza in colectii si scoate un raport.

Rulare (din radacina depozitului):
    python -m arsenal.privesc.enum arsenal/privesc/start
    python -m arsenal.privesc.enum arsenal/privesc/start --json
"""
import argparse
import json
import os

# multime: verificarea "nume in GTFO" e rapida si nu conteaza ordinea
GTFO = {"find", "vim.basic", "vim", "nmap", "cp", "bash",
        "less", "awk", "python3", "perl"}


# ---------- A1. lista liniilor ----------
def citeste_linii(cale):
    """Lista liniilor curate: fara spatii la capete, fara goale, fara comentarii (#)."""
    with open(cale, encoding="utf-8") as f:
        return [ln.strip() for ln in f
                if ln.strip() and not ln.strip().startswith("#")]


# ---------- A2. numele fisierului ----------
def nume(cale):
    """Ce e dupa ultimul "/": /usr/bin/find -> find."""
    return cale.rsplit("/", 1)[-1]


# ---------- A3. SUID: lista de dictionare ----------
def suid_constatari(cale):
    """O fisa pentru fiecare cale SUID unica, in ordine sortata."""
    cai = citeste_linii(cale)
    return [{"cale": c,
             "nume": nume(c),
             "risc": "mare" if nume(c) in GTFO else "normal"}
            for c in sorted(set(cai))]          # set() scoate dublurile


# ---------- A4. sudo (tuplu) si cron ----------
def sudo_constatari(cale):
    """Linii 'user : drept' -> lista de dictionare."""
    out = []
    for ln in citeste_linii(cale):
        user, drept = ln.split(" : ", 1)        # despachetare in tuplu
        out.append({"user": user.strip(),
                    "drept": drept.strip(),
                    "risc": "mare" if "NOPASSWD" in drept else "normal"})
    return out


def cron_constatari(cale):
    """Linii din /etc/crontab: 5 campuri de program, apoi userul si comanda."""
    out = []
    for ln in citeste_linii(cale):
        campuri = ln.split()
        out.append({"user": campuri[5],
                    "comanda": " ".join(campuri[6:])})
    return out


def enumereaza(d):
    """Raportul: dictionar categorie -> lista constatarilor ei."""
    return {
        "suid": suid_constatari(os.path.join(d, "suid.txt")),
        "sudo": sudo_constatari(os.path.join(d, "sudo.txt")),
        "cron": cron_constatari(os.path.join(d, "crontab.txt")),
    }


# ---------- A5. raportul ----------
def main():
    p = argparse.ArgumentParser(description="Enumerare spre root din capturi (Lab 9)")
    p.add_argument("capturi", help="folderul cu suid.txt, sudo.txt, crontab.txt")
    p.add_argument("--json", action="store_true", help="afiseaza raportul ca JSON")
    a = p.parse_args()

    raport = enumereaza(a.capturi)
    if a.json:
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    for categorie, lista in raport.items():
        # .get: constatarile cron nu au cheia "risc"
        mari = [c for c in lista if c.get("risc") == "mare"]
        print(f"{categorie}: {len(lista)} gasite, {len(mari)} cu risc mare")

    # multimea userilor din sudo REUNITA cu multimea userilor din cron
    useri = {c["user"] for c in raport["sudo"]} | {c["user"] for c in raport["cron"]}
    print("utilizatori implicati:", ", ".join(sorted(useri)))

    cale_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enum.json")
    with open(cale_json, "w", encoding="utf-8") as f:
        json.dump(raport, f, indent=2, ensure_ascii=False)
    print("Raport salvat in enum.json")


if __name__ == "__main__":
    main()
