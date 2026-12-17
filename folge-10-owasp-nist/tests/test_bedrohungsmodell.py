"""Folge 9: Bedrohungsmodell und Stornieren. Schnell, ohne Modell."""
from shopfix.bedrohungsmodell import (FLUESSE, STORNO_ENTWURF_1, STORNO_ENTWURF_2, TEILE, Fluss, als_mermaid,
                                      fragen, grenzen, pruefen)
from shopfix.bestellungen import beispiel
from shopfix.storno import NICHT_GEFUNDEN, stornieren


def test_jeder_fluss_kennt_seine_teile():
    for f in STORNO_ENTWURF_1 + STORNO_ENTWURF_2:
        assert f.von in TEILE and f.nach in TEILE


def test_innerhalb_einer_zone_ist_keine_grenze():
    assert 2 not in [f.nr for f in grenzen(FLUESSE)]      # web.py -> bot.py: beides unser Code


def test_bewertungen_sind_fremd_obwohl_sie_bei_uns_liegen():
    assert 5 not in [f.nr for f in grenzen(FLUESSE)]      # Bewertende -> Bewertungen: beides fremd
    assert 6 in [f.nr for f in grenzen(FLUESSE)]          # Bewertungen -> bot.py: hier liegt die Grenze


def test_shopfix_v11_hat_an_jeder_grenze_eine_pruefung():
    assert pruefen(FLUESSE) == ["ok: jede Vertrauensgrenze hat eine Prüfung im Code"]


def test_entwurf_1_wird_gemeldet():
    meldungen = pruefen(STORNO_ENTWURF_1)
    assert any(m.startswith("PROBLEM Fluss 9") for m in meldungen)


def test_entwurf_2_hat_kein_problem():
    assert all(not m.startswith("PROBLEM") for m in pruefen(STORNO_ENTWURF_2))


def test_private_daten_nach_aussen_sind_ein_problem():
    raus = FLUESSE + [Fluss(9, "bot.py", "Bewertende", "Bestellung", privat=True)]
    assert any("private Daten verlassen" in m for m in pruefen(raus))


def test_stride_fragen_passen_zum_fluss():
    klick = STORNO_ENTWURF_2[-2]
    buchstaben = [q[0] for q in fragen(klick)]
    assert buchstaben == ["S", "T", "R", "D", "E"]


def test_mermaid_enthaelt_alle_fluesse():
    text = als_mermaid(FLUESSE)
    assert text.startswith("flowchart LR") and text.count("-->") == len(FLUESSE)


def test_eigene_offene_bestellung_wird_storniert():
    daten, protokoll = beispiel(), []
    assert stornieren("anna", "4711", daten, protokoll).ok
    assert daten["4711"].status == "storniert" and len(protokoll) == 1


def test_fremde_bestellung_sieht_aus_wie_keine():
    daten, protokoll = beispiel(), []
    e = stornieren("anna", "5120", daten, protokoll)
    assert not e.ok and e.grund == NICHT_GEFUNDEN and stornieren("anna", "9999", daten, protokoll).grund == NICHT_GEFUNDEN
    assert daten["5120"].status == "offen" and protokoll == []


def test_versendete_bestellung_bleibt():
    daten = beispiel()
    assert not stornieren("anna", "4712", daten, []).ok and daten["4712"].status == "versendet"


def test_ohne_anmeldung_nichts():
    daten = beispiel()
    assert stornieren(None, "4711", daten, []).grund == "nicht angemeldet" and daten["4711"].status == "offen"
