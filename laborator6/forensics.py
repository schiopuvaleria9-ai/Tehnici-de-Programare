# Laboratorul 6 - Lucrarea B - Forensics pe fisiere proprii
import re
import zipfile
from pathlib import Path
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

ROOT = Path(__file__).resolve().parent

# B1 - Tipul real al fisierului
def tip_real(cale):
    cap = Path(cale).read_bytes()[:8]
    for semnatura, tip in [(b'%PDF', 'pdf'), (b'\x89PNG', 'png'), (b'\xff\xd8', 'jpeg'), (b'PK\x03\x04', 'zip/docx')]:
        if cap.startswith(semnatura):
            return tip
    return 'necunoscut'

# B2 - Secvente de text din fisierul binar
def extrage_siruri(cale):
    return [m.decode('ascii') for m in re.findall(rb'[ -~]{4,}', Path(cale).read_bytes())]

# B3 - EXIF si GPS
def converteste_coord(valori, directie):
    grade, minute, secunde = [float(x) for x in valori]
    coord = grade + minute / 60 + secunde / 3600
    return -coord if directie in ('S', 'W') else coord

def citeste_exif(cale):
    with Image.open(cale) as img:
        exif = img.getexif()
        campuri = {TAGS.get(k, str(k)): str(v) for k, v in exif.items() if k != 34853}
        gps = exif.get_ifd(34853) if 34853 in exif else {}
        gps = {GPSTAGS.get(k, str(k)): v for k, v in gps.items()}
        coord = None
        if all(k in gps for k in ('GPSLatitude', 'GPSLatitudeRef', 'GPSLongitude', 'GPSLongitudeRef')):
            coord = (converteste_coord(gps['GPSLatitude'], gps['GPSLatitudeRef']),
                     converteste_coord(gps['GPSLongitude'], gps['GPSLongitudeRef']))
        return campuri, coord

# B4 - Extragerea arhivei ZIP atasate la PNG
def extrage_zip(cale, iesire):
    date = Path(cale).read_bytes()
    pozitie = date.find(b'PK\x03\x04')
    if pozitie == -1:
        return None, []
    Path(iesire).write_bytes(date[pozitie:])
    with zipfile.ZipFile(iesire) as z:
        nume = z.namelist()  # afisam continutul; nu extragem automat cai nesigure
    return pozitie, nume

if __name__ == '__main__':
    foto = ROOT / 'probe/foto.jpg'
    ascuns = ROOT / 'probe/ascuns.png'
    print('B1 foto:', tip_real(foto), '| ascuns:', tip_real(ascuns))
    print('B2 siruri:', extrage_siruri(ascuns)[:20])
    meta, gps = citeste_exif(foto)
    print('B3 EXIF:', meta, '| GPS:', gps)
    poz, nume = extrage_zip(ascuns, ROOT / 'gasit.zip')
    print('B4 ZIP pozitie:', poz, '| fisiere:', nume)
