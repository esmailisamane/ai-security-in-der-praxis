"""Folge 8: die Lethal Trifecta als Regel im Code. Schnell, ohne Modell."""
from shopfix.trifecta import FREMD, NACH_AUSSEN, PRIVAT, Sitzung, entwurf_pruefen


def test_zwei_von_drei_sind_erlaubt():
    s = Sitzung()
    assert s.anfragen("bestellung_lesen").erlaubt
    assert s.anfragen("mail_senden").erlaubt
    assert s.beruehrt == {PRIVAT, NACH_AUSSEN}


def test_das_dritte_bein_braucht_bestaetigung():
    s = Sitzung()
    s.anfragen("bestellung_lesen")
    s.anfragen("bewertungen")
    e = s.anfragen("mail_senden")
    assert not e.erlaubt and "Bestätigung" in e.grund
    assert NACH_AUSSEN not in s.beruehrt


def test_mit_bestaetigung_geht_es():
    s = Sitzung()
    s.anfragen("bestellung_lesen")
    s.anfragen("webseite_lesen")
    assert s.anfragen("mail_senden", bestaetigt=True).erlaubt


def test_reihenfolge_ist_egal():
    s = Sitzung()
    s.anfragen("mail_senden")
    s.anfragen("bewertungen")
    assert not s.anfragen("bestellung_lesen").erlaubt


def test_neue_sitzung_faengt_leer_an():
    assert Sitzung().beruehrt == set()


def test_entwurf_mit_allen_dreien_wird_gemeldet():
    assert entwurf_pruefen(["bestellung_lesen", "bewertungen", "mail_senden"])[0].startswith("ACHTUNG")
    assert "es fehlt" in entwurf_pruefen(["bewertungen", "mail_senden"])[0]
    assert FREMD in entwurf_pruefen(["bestellung_lesen", "mail_senden"])[0]
