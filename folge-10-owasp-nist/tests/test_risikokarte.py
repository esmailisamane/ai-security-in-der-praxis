from shopfix.risikokarte import (NIST_ZIELE, OWASP_2026, SHOPFIX, SHOPFIX_V1, STATUS, Eintrag, bericht,
                                 pruefen)


def test_zehn_offizielle_eintraege():
    assert list(OWASP_2026) == [f"LLM{i:02}" for i in range(1, 11)]
    assert OWASP_2026["LLM03"][0] == "Excessive Agency"
    assert OWASP_2026["LLM08"][0] == "Hidden Context Exposure"
    assert OWASP_2026["LLM10"][0] == "Improper Output Handling"


def test_erste_karte_vergisst_zwei_risiken():
    meldungen = pruefen(SHOPFIX_V1)
    assert [m.split()[1] for m in meldungen] == ["LLM04", "LLM09"]
    assert all(m.startswith("FEHLT") for m in meldungen)


def test_fertige_karte_ist_vollstaendig():
    assert pruefen(SHOPFIX) == ["ok: alle 10 Risiken stehen auf der Karte, jeder offene Punkt hat einen Plan"]


def test_jeder_eintrag_gueltig():
    for e in SHOPFIX:
        assert e.risiko in OWASP_2026
        assert e.status in STATUS
        assert e.nist in NIST_ZIELE


def test_geschuetzt_braucht_schutz():
    falsch = [Eintrag("LLM01", "Chat", "", "Folge 3", "geschützt")]
    assert "braucht einen Schutz" in pruefen(falsch)[-1]


def test_offen_braucht_plan():
    falsch = [Eintrag("LLM06", "Klicks", "", "", "offen")]
    assert "braucht einen Plan" in pruefen(falsch)[-1]


def test_bericht_zeigt_alle_zehn_in_reihenfolge():
    koepfe = [z.split()[0] for z in bericht(SHOPFIX) if z.startswith("LLM")]
    assert koepfe == list(OWASP_2026)
