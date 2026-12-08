# Laboratorul 6 - Forensics si steganografie

Toate exercitiile A1-A7 si B1-B6 sunt marcate in cod. Probele sunt demonstrative, create local deoarece scriptul original `probe/pregateste.py` nu a fost furnizat.

## Rulare din directorul laborator6

```powershell
python -m pip install pillow pytest
python probe/pregateste.py
python arsenal/forensics/decode.py U2FsdXQ=
python arsenal/forensics/decode.py probe/mesaj.txt --fisier
python arsenal/forensics/decode.py probe/xor.bin --fisier
python forensics.py
python lsb.py
python -m pytest -q
```

Folositi doar fisierele proprii sau pentru care aveti permisiune.
