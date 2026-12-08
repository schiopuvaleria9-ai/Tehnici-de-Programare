# Laboratorul 6. Informații invizibile: forensics și steganografie

**Disciplina:** Tehnici de programare  
**Student:** ____________________  
**Grupa:** ____________________

## Scopul lucrării
Dezvoltarea în Python a două unelte pentru analiza fișierelor proprii: un decoder de codări și un program de forensics și steganografie.

## Lucrarea A
- **A1:** Am convertit textul `Salut` în bytes (`b'Salut'`), am afișat primul octet (83) și reprezentarea hex (`53616c7574`).
- **A2:** Funcția `ghici_strat()` identifică URL, hex și Base64 folosind expresii regulate și validare.
- **A3:** Funcția `desfa()` transformă codarea identificată în bytes.
- **A4:** Funcția `decodare_multipla()` desface succesiv straturi de codare (maximum 8 pași).
- **A5:** Funcția `xor_candidati()` verifică toate cele 256 de chei XOR pe un octet, pentru proba proprie. **Cheia demonstrativă:** 42; mesajul: `FLAG{xor_demo_cheie_42}`.
- **A6:** Am comparat hash-ul MD5 din proba locală cu o listă de cuvinte demonstrative. **Parola demonstrativă:** `lab6demo`.
- **A7:** Scriptul acceptă argumente în linia de comandă, produce `arsenal/forensics/fisa.json` și include teste automate.

**Mesajul demonstrativ cu straturi:** `FLAG{laborator_6_demo}` (Base64 → hex → Base64).

## Lucrarea B
- **B1:** Tipul real identificat: `foto.jpg` = JPEG; `ascuns.png` = PNG.
- **B2:** Au fost extrase secvențe ASCII imprimabile din imaginea binară, inclusiv indiciul `indiciu.txt`.
- **B3:** EXIF demonstrativ: Make = Laborator demonstrativ; Model = Imagine de test. **GPS fictiv, introdus în proba demonstrativă:** latitudine 47.016667, longitudine 28.833333.
- **B4:** Arhiva ZIP a fost detectată la octetul 360, salvată în `gasit.zip`. Conține `indiciu.txt` cu mesajul `FLAG{zip_ascuns_demo}`.
- **B5:** Am ascuns `FLAG{ascuns_in_pixeli}` în biții LSB ai canalelor RGB și am salvat imaginea `stego.png`.
- **B6:** Am citit biții LSB și am recuperat corect mesajul `FLAG{ascuns_in_pixeli}`.

## Testare
Comanda `python -m pytest -q` a trecut toate cele **4 teste**. Biblioteca Pillow a afișat avertismente de depreciere pentru `getdata()`, fără a afecta rezultatul.

## Concluzie
În această lucrare am învățat să diferențiez codarea de criptare și hashing, să inspectez octeții și semnăturile reale ale fișierelor, să citesc metadate EXIF și coordonate GPS, să identific o arhivă ZIP atașată unei imagini și să ascund și să recuperez un mesaj folosind metoda LSB. Exercițiile au demonstrat că un fișier poate conține informații care nu sunt vizibile la deschiderea obișnuită. Toate probele analizate au fost create local, în scop educațional.

**Notă:** Rezultatele de mai sus provin din probe demonstrative generate pentru acest pachet, nu din scriptul original al profesorului, care nu a fost atașat.
