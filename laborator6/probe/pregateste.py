# Probe demonstrative generate local, NU sunt probele profesorului
import base64
import hashlib
import io
import zipfile
from pathlib import Path
from PIL import Image
from PIL.TiffImagePlugin import IFDRational

P = Path(__file__).resolve().parent
P.mkdir(exist_ok=True)
mesaj = 'FLAG{laborator_6_demo}'
straturi = base64.b64encode(base64.b64encode(mesaj.encode()).hex().encode()).decode()
(P / 'mesaj.txt').write_text(straturi, encoding='utf-8')
(P / 'xor.bin').write_bytes(bytes(x ^ 42 for x in b'FLAG{xor_demo_cheie_42}'))
(P / 'wordlist.txt').write_text('parola\nstudent\nsecuritate\nlab6demo\n', encoding='utf-8')
(P / 'hashuri.txt').write_text(hashlib.md5(b'lab6demo').hexdigest() + '\n', encoding='utf-8')
img = Image.new('RGB', (160, 120), (123, 175, 208))
exif = Image.Exif()
exif[271] = 'Laborator demonstrativ'
exif[272] = 'Imagine de test'
exif[34853] = {1: 'N', 2: (IFDRational(47, 1), IFDRational(1, 1), IFDRational(0, 1)),
               3: 'E', 4: (IFDRational(28, 1), IFDRational(50, 1), IFDRational(0, 1))}
img.save(P / 'foto.jpg', exif=exif)
img.save(P / 'ascuns.png')
buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w') as z:
    z.writestr('indiciu.txt', 'Arhiva demonstrativa: FLAG{zip_ascuns_demo}')
with (P / 'ascuns.png').open('ab') as f:
    f.write(buf.getvalue())
print('Probe demonstrative create in', P)
