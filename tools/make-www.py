"""Copiază pagina din /mnt/project-files/alfabet/index.html (sau calea dată) în www/,
cu fontul inclus local în loc de Google Fonts, ca aplicația să meargă fără internet."""
import re, shutil, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else root / "page" / "index.html")
s = src.read_text(encoding="utf-8")
s = re.sub(r'\s*<link rel="preconnect"[^>]*>', "", s)
RANGE = {"latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
         "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"}
faces = "".join(
    f'@font-face{{font-family:Fredoka;font-weight:{w};font-display:swap;src:url(fonts/fredoka-{sub}-{w}-normal.woff2) format("woff2");unicode-range:{RANGE[sub]}}}\n'
    for w in (500, 600, 700) for sub in ("latin-ext", "latin"))
s = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>', "<style>\n" + faces + "</style>", s)
assert "fonts.googleapis" not in s
# Capacitor core: fără el, pluginurile native (voce, microfon) nu sunt accesibile din pagină.
i = s.rindex("<script>")
s = s[:i] + '<script src="capacitor.js"></script>\n' + s[i:]
out = root / "www"; (out / "fonts").mkdir(parents=True, exist_ok=True)
(out / "index.html").write_text(s, encoding="utf-8")
fdir = root / "node_modules/@fontsource/fredoka/files"
for w in (500, 600, 700):
    for sub in ("latin-ext", "latin"):
        n = f"fredoka-{sub}-{w}-normal.woff2"; shutil.copy(fdir / n, out / "fonts" / n)
shutil.copy(root / "node_modules/@capacitor/core/dist/capacitor.js", out / "capacitor.js")
print("www gata:", out)
