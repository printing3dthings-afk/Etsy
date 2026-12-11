"""Rebuild fonts/ from the official Google Fonts sources (github.com/google/fonts).

    python3 tools/fonts_build.py            # downloads into a temp folder, writes fonts/
    python3 tools/fonts_build.py DL_DIR     # use files already downloaded to DL_DIR/<family>/...

Variable fonts are pinned to the named weight (names updated, overlaps removed),
so PIL, fontconfig/OpenSCAD text() and tools/print_shapes.py all get that weight.
Dec 11 2026: 8 files in fonts/ were saved GitHub HTML pages, and Montserrat-Bold /
Raleway-Bold were variable fonts that render as Thin. tests/test_font_library.py
keeps that from coming back. Every font here is OFL-1.1 or Apache-2.0: free for
commercial use on products, packaging and videos.
"""
import sys, shutil, pathlib, tempfile, time, urllib.request
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "fonts"
RAW = "https://raw.githubusercontent.com/google/fonts/main/"
APACHE = {"luckiestguy", "permanentmarker"}
(OUT / "licenses").mkdir(parents=True, exist_ok=True)

# out file, source (family dir / file), weight or None for a static copy, licence family
JOBS = [
    # repairs: these were saved GitHub HTML pages or variable fonts stuck at Thin
    ("Oswald-Bold.ttf", "oswald/Oswald[wght].ttf", 700, "oswald"),
    ("Cinzel-Regular.ttf", "cinzel/Cinzel[wght].ttf", 400, "cinzel"),
    ("CormorantGaramond-Bold.ttf", "cormorantgaramond/CormorantGaramond[wght].ttf", 700, "cormorantgaramond"),
    ("CormorantGaramond-Italic.ttf", "cormorantgaramond/CormorantGaramond-Italic[wght].ttf", 400, "cormorantgaramond"),
    ("CormorantGaramond-BoldItalic.ttf", "cormorantgaramond/CormorantGaramond-Italic[wght].ttf", 700, "cormorantgaramond"),
    ("DancingScript-Bold.ttf", "dancingscript/DancingScript[wght].ttf", 700, "dancingscript"),
    ("IMFellEnglish-Regular.ttf", "imfellenglish/IMFeENrm28P.ttf", None, "imfellenglish"),
    ("PlayfairDisplay-Italic.ttf", "playfairdisplay/PlayfairDisplay-Italic[wght].ttf", 400, "playfairdisplay"),
    ("Montserrat-Bold.ttf", "montserrat/Montserrat[wght].ttf", 700, "montserrat"),
    ("Raleway-Bold.ttf", "raleway/Raleway[wght].ttf", 700, "raleway"),
    # new
    ("Anton-Regular.ttf", "anton/Anton-Regular.ttf", None, "anton"),
    ("ArchivoBlack-Regular.ttf", "archivoblack/ArchivoBlack-Regular.ttf", None, "archivoblack"),
    ("Barlow-Bold.ttf", "barlow/Barlow-Bold.ttf", None, "barlow"),
    ("Barlow-SemiBold.ttf", "barlow/Barlow-SemiBold.ttf", None, "barlow"),
    ("Nunito-ExtraBold.ttf", "nunito/Nunito[wght].ttf", 800, "nunito"),
    ("VarelaRound-Regular.ttf", "varelaround/VarelaRound-Regular.ttf", None, "varelaround"),
    ("Baloo2-ExtraBold.ttf", "baloo2/Baloo2[wght].ttf", 800, "baloo2"),
    ("Pacifico-Regular.ttf", "pacifico/Pacifico-Regular.ttf", None, "pacifico"),
    ("Lobster-Regular.ttf", "lobster/Lobster-Regular.ttf", None, "lobster"),
    ("KaushanScript-Regular.ttf", "kaushanscript/KaushanScript-Regular.ttf", None, "kaushanscript"),
    ("BlackOpsOne-Regular.ttf", "blackopsone/BlackOpsOne-Regular.ttf", None, "blackopsone"),
    ("AllertaStencil-Regular.ttf", "allertastencil/AllertaStencil-Regular.ttf", None, "allertastencil"),
    ("StardosStencil-Bold.ttf", "stardosstencil/StardosStencil-Bold.ttf", None, "stardosstencil"),
    ("Bungee-Regular.ttf", "bungee/Bungee-Regular.ttf", None, "bungee"),
    ("RussoOne-Regular.ttf", "russoone/RussoOne-Regular.ttf", None, "russoone"),
    ("LuckiestGuy-Regular.ttf", "luckiestguy/LuckiestGuy-Regular.ttf", None, "luckiestguy"),
    ("PermanentMarker-Regular.ttf", "permanentmarker/PermanentMarker-Regular.ttf", None, "permanentmarker"),
    ("Righteous-Regular.ttf", "righteous/Righteous-Regular.ttf", None, "righteous"),
    ("SairaStencilOne-Regular.ttf", "sairastencilone/SairaStencilOne-Regular.ttf", None, "sairastencilone"),
]



def fetch(url, dest):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(r.read())
            return
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))   # raw.githubusercontent rate-limits bursts (HTTP 429)


DL = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(tempfile.mkdtemp(prefix="gfonts_"))
for _out, src, _wt, lic in JOBS:
    tree = "apache" if lic in APACHE else "ofl"
    if not (DL / src).exists():
        fetch(RAW + f"{tree}/{src}".replace("[", "%5B").replace("]", "%5D"), DL / src)
    lf = DL / f"{lic}.LICENSE.txt"
    if not lf.exists():
        fetch(RAW + f"{tree}/{lic}/" + ("LICENSE.txt" if tree == "apache" else "OFL.txt"), lf)
    shutil.copy(lf, OUT / "licenses" / f"{lic}-{'Apache-2.0' if tree == 'apache' else 'OFL'}.txt")

for out, src, wt, lic in JOBS:
    f = TTFont(DL / src)
    if wt is not None:
        f = instancer.instantiateVariableFont(f, {"wght": wt}, updateFontNames=True, overlap=instancer.OverlapMode.REMOVE)
        f["OS/2"].usWeightClass = wt
    assert "fvar" not in f, out
    f.save(OUT / out)
    g = TTFont(OUT / out)
    print(f"{out:36s} wt={g['OS/2'].usWeightClass} family={g['name'].getBestFamilyName()!r} style={g['name'].getBestSubFamilyName()!r}")

# web copy that was also an HTML page
w = instancer.instantiateVariableFont(TTFont(DL / "dancingscript/DancingScript[wght].ttf"), {"wght": 400}, updateFontNames=True)
w.flavor = "woff2"
w.save(OUT / "DancingScript-Regular.woff2")
print("DancingScript-Regular.woff2 ok")


