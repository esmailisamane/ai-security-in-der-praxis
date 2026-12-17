"""Folge 10: ShopFix auf der OWASP Top 10 for LLM Applications 2026.

    uv run python versuche/zeigen.py erste     # pruefen() auf der ersten Karte (aus dem Gedächtnis)
    uv run python versuche/zeigen.py pruefen   # pruefen() auf der verbesserten Karte
    uv run python versuche/zeigen.py bericht   # die ganze Karte, ein Block pro Risiko
"""
import sys

from shopfix.risikokarte import SHOPFIX, SHOPFIX_V1, bericht, pruefen, zaehlen

modus = sys.argv[1] if len(sys.argv) > 1 else "bericht"

if modus == "erste":
    for m in pruefen(SHOPFIX_V1):
        print(m)
elif modus == "pruefen":
    for m in pruefen(SHOPFIX):
        print(m)
    print(zaehlen(SHOPFIX))
elif modus == "bericht":
    for z in bericht(SHOPFIX):
        print(z)
    print()
    print(zaehlen(SHOPFIX))
