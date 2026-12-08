# Laboratorul 6 - A7 - Teste automate
from arsenal.forensics.decode import desfa, ghici_strat, decodare_multipla
from lsb import ascunde, dezvaluie
from pathlib import Path

def test_base64():
    strat, b = desfa('U2FsdXQ=')
    assert strat == 'base64'
    assert b == b'Salut'

def test_hex_url():
    assert desfa('48656c6c6f') == ('hex', b'Hello')
    assert desfa('%2Fetc') == ('url', b'/etc')

def test_straturi():
    assert decodare_multipla('NTM1OTU3NTk=')[0] == 'SYWY'

def test_lsb():
    src = Path(__file__).resolve().parents[1] / 'probe/foto.jpg'
    dst = src.parent / 'test_stego.png'
    ascunde(src, dst, 'Salut')
    assert dezvaluie(dst) == 'Salut'
    dst.unlink()
