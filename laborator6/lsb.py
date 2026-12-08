# Laboratorul 6 - B5/B6 - Steganografie LSB
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent

# B5 - Ascunderea mesajului in canalele RGB
def ascunde(sursa, destinatie, mesaj):
    with Image.open(sursa) as original:
        img = original.convert('RGB')
    date = mesaj.encode('utf-8') + b'\x00'  # terminatorul mesajului
    biti = ''.join(f'{octet:08b}' for octet in date)
    canale = [v for pixel in img.getdata() for v in pixel]
    if len(biti) > len(canale):
        raise ValueError('Imaginea este prea mica pentru mesaj')
    for i, bit in enumerate(biti):
        canale[i] = (canale[i] & ~1) | int(bit)
    pixeli = [tuple(canale[i:i+3]) for i in range(0, len(canale), 3)]
    img.putdata(pixeli)
    img.save(destinatie, format='PNG')

# B6 - Citirea mesajului din ultimii biti
def dezvaluie(cale):
    with Image.open(cale) as img:
        canale = (v for pixel in img.convert('RGB').getdata() for v in pixel)
        octeti = bytearray()
        acum = 0
        nr = 0
        for canal in canale:
            acum = (acum << 1) | (canal & 1)
            nr += 1
            if nr == 8:
                if acum == 0:
                    return octeti.decode('utf-8')
                octeti.append(acum)
                acum = nr = 0
    raise ValueError('Nu exista terminator de mesaj')

if __name__ == '__main__':
    ascunde(ROOT / 'probe/foto.jpg', ROOT / 'stego.png', 'FLAG{ascuns_in_pixeli}')
    print('B6 mesaj recuperat:', dezvaluie(ROOT / 'stego.png'))
