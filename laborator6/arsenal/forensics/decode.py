# Laboratorul 6 - Lucrarea A - Decoder universal
# Student: completati numele
import argparse
import base64
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote_to_bytes

ROOT = Path(__file__).resolve().parents[2]

# A1 - Text si octeti
def demonstratie_bytes():
    s = 'Salut'
    b = s.encode()
    print('A1:', b, b[0], b.hex(), bytes.fromhex(b.hex()))

# A2 - Identificarea codarii
def ghici_strat(s):
    s = s.strip()
    if re.search(r'%[0-9a-fA-F]{2}', s):
        return 'url'
    if len(s) >= 2 and len(s) % 2 == 0 and re.fullmatch(r'[0-9a-fA-F]+', s):
        return 'hex'
    if len(s) >= 4 and len(s) % 4 == 0 and re.fullmatch(r'[A-Za-z0-9+/]*={0,2}', s):
        try:
            base64.b64decode(s, validate=True)
            return 'base64'
        except ValueError:
            pass
    return 'necunoscut'

# A3 - Decodarea unui strat
def desfa(s):
    strat = ghici_strat(s)
    if strat == 'url':
        return strat, unquote_to_bytes(s)
    if strat == 'hex':
        return strat, bytes.fromhex(s)
    if strat == 'base64':
        return strat, base64.b64decode(s, validate=True)
    return strat, s.encode('utf-8')

# A4 - Decodarea mai multor straturi
def citibil(b):
    return bool(b) and all(32 <= c < 127 for c in b)

def decodare_multipla(s, limita=8):
    pasi = []
    for _ in range(limita):
        strat, rezultat = desfa(s)
        if strat == 'necunoscut':
            break
        try:
            nou = rezultat.decode('utf-8')
        except UnicodeDecodeError:
            pasi.append({'strat': strat, 'rezultat_hex': rezultat.hex()})
            break
        pasi.append({'strat': strat, 'rezultat': nou})
        if nou == s:
            break
        s = nou
        if ghici_strat(s) == 'necunoscut':
            break
    return s, pasi

# A5 - XOR pe un octet: afisam candidatii lizibili
def xor_candidati(date):
    return [(k, bytes(b ^ k for b in date).decode('ascii'))
            for k in range(256) if citibil(bytes(b ^ k for b in date))]

# A6 - Verificarea hash-urilor de laborator cu dictionar
def cauta_hash(tinta, cuvinte):
    algoritmi = {32: 'md5', 40: 'sha1', 64: 'sha256'}
    alg = algoritmi.get(len(tinta))
    if not alg or not re.fullmatch(r'[0-9a-fA-F]+', tinta):
        return None, None
    for cuv in cuvinte:
        cuv = cuv.strip()
        if hashlib.new(alg, cuv.encode('utf-8')).hexdigest() == tinta.lower():
            return alg, cuv
    return alg, None

# A7 - Argumente si raport JSON
def main():
    p = argparse.ArgumentParser(description='Decoder pentru probe proprii de laborator')
    p.add_argument('intrare', help='sir sau cale catre fisier')
    p.add_argument('--fisier', action='store_true')
    a = p.parse_args()
    if a.fisier:
        date = Path(a.intrare).read_bytes()
        try:
            s = date.decode('utf-8').strip()
        except UnicodeDecodeError:
            s = None
        if s is None:
            rezultat = {'strat': 'binar', 'rezultat': date.hex(),
                        'xor_candidati': [{'cheie': k, 'text': t} for k, t in xor_candidati(date)][:30]}
        else:
            text, pasi = decodare_multipla(s)
            rezultat = {'strat': pasi[0]['strat'] if pasi else 'necunoscut', 'rezultat': text, 'pasi': pasi}
    else:
        text, pasi = decodare_multipla(a.intrare)
        rezultat = {'strat': pasi[0]['strat'] if pasi else 'necunoscut', 'rezultat': text, 'pasi': pasi}
    # A5 si A6 - analiza probelor locale, daca exista
    xor_path = ROOT / 'probe/xor.bin'
    if xor_path.exists():
        rezultat['xor_candidati_proba'] = [{'cheie': k, 'text': t} for k, t in xor_candidati(xor_path.read_bytes()) if 'FLAG{' in t]
    hash_path = ROOT / 'probe/hashuri.txt'
    word_path = ROOT / 'probe/wordlist.txt'
    if hash_path.exists() and word_path.exists():
        tinta = hash_path.read_text().splitlines()[0].strip()
        alg, parola = cauta_hash(tinta, word_path.read_text().splitlines())
        rezultat['hash_proba'] = {'algoritm': alg, 'parola_gasita': parola}
    destinatie = ROOT / 'arsenal' / 'forensics' / 'fisa.json'
    destinatie.write_text(json.dumps(rezultat, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(rezultat, indent=2, ensure_ascii=False))
    print('Fisa salvata:', destinatie)

if __name__ == '__main__':
    demonstratie_bytes()
    main()
