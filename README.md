# Alfabetul Anjei (aplicație Android)

Aplicația este pagina din `page/index.html` (aceeași cu artefactul de pe Claude), împachetată cu [Capacitor](https://capacitorjs.com).
În aplicație, vocea și microfonul vin direct de la Android (limba română `ro-RO` sau germană `de-DE`, după butonul RO/DE), iar fontul este inclus, așa că merge fără internet și fără cont.

## Cum se construiește

### Varianta A: automat, pe GitHub
1. Puneți acest folder într-un depozit GitHub privat.
2. La fiecare schimbare pe `main`, fluxul `.github/workflows/android.yml` construiește:
   - `app-debug.apk`, pe care îl puteți instala direct pe tabletă pentru probă;
   - `app-release.aab`, pachetul pentru Google Play, dar numai după ce adăugați cheia de semnare (vezi mai jos).
3. Fișierele apar la Actions → ultima rulare → Artifacts.

### Varianta B: pe calculatorul dvs.
Aveți nevoie de Node.js 22, Python 3 și [Android Studio](https://developer.android.com/studio).
```
npm ci
python3 tools/make-www.py
npx cap sync android
npx cap open android      # deschide proiectul în Android Studio
```
Din Android Studio: Build → Generate Signed App Bundle.

## Cheia de semnare (o singură dată, păstrați-o bine!)
Fără această cheie nu mai puteți publica actualizări.
```
keytool -genkeypair -v -keystore anja.jks -alias anja -keyalg RSA -keysize 2048 -validity 10000
```
Pentru varianta A, în GitHub → Settings → Secrets and variables → Actions adăugați:
`ANJA_KEYSTORE_B64` (rezultatul comenzii `base64 -w0 anja.jks`), `ANJA_KEYSTORE_PASSWORD`, `ANJA_KEY_ALIAS` (`anja`), `ANJA_KEY_PASSWORD`.
Nu puneți niciodată fișierul `.jks` în depozit.

## Schimbarea aplicației
Modificați `page/index.html` (literele, cuvintele și jocurile sunt la începutul scriptului), apoi la fiecare versiune nouă măriți `versionCode` în `android/app/build.gradle`.

## Pași pentru Google Play
1. [Cont de dezvoltator Google Play](https://play.google.com/console/signup): 25 $ o singură dată, cu verificarea identității.
2. Creați aplicația, apoi completați **Public țintă**: „5 ani și sub” și/sau „6–8 ani”. Aplicația intră astfel sub [politica Families](https://support.google.com/googleplay/android-developer/answer/9893335).
3. **Politica de confidențialitate**: textul din `PRIVACY.md` trebuie publicat la o adresă web (de exemplu GitHub Pages) și trecut în consolă.
4. **Data safety**: aplicația nu colectează și nu trimite date. Microfonul este folosit doar pe dispozitiv, prin recunoașterea vocală a telefonului.
5. **Testare închisă**: la conturile personale noi, minimum 12 testeri timp de 14 zile ([regula Google](https://support.google.com/googleplay/android-developer/answer/14151465)), apoi cererea de producție.
6. Fișa magazinului: pictograma (`assets/icon-only.png`, 512×512), capturi de ecran de pe tabletă și telefon și o scurtă descriere.
