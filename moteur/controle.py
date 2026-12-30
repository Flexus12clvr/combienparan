"""Bloque ce qui n'est pas publiable : python -m moteur.controle"""
import re
import subprocess
import sys

import imageio_ffmpeg
from PIL import Image

from moteur.planning import TOUT, etat, expiration, programme
from moteur.socle import SORTIES


def verifier(ident, jour):
    x, d, pb = TOUT[ident], SORTIES / ident, []
    leg = (d / "legende.txt").read_text(encoding="utf-8") if (d / "legende.txt").exists() else ""
    if not leg:
        return ["contenu non produit"]
    if len(leg) > 2200:
        pb.append(f"légende trop longue ({len(leg)})")
    if len(re.findall(r"#\w+", leg)) > 5:
        pb.append("plus de 5 hashtags")
    if re.search(r"\bnan\b|\bNone\b|undefined|\{", leg):
        pb.append("texte mal calculé")
    fin = expiration(ident)
    if fin and jour.isoformat() > fin and ident not in etat()["publies"]:
        pb.append(f"prix périmé depuis le {fin} : mettre à jour data/prix.json puis régénérer")
    if ident[0] == "C":
        ims = sorted(d.glob("[0-9]*.jpg"))
        if len(ims) != len(x["pages"]) + 1:
            pb.append(f"{len(ims)} images au lieu de {len(x['pages']) + 1}")
        for f in ims:
            with Image.open(f) as im:
                if im.size != (1080, 1350) or im.format != "JPEG" or f.stat().st_size > 8e6:
                    pb.append(f"{f.name} : format refusé par Instagram")
        if len((d / "alt.txt").read_text(encoding="utf-8").strip().splitlines()) != len(ims):
            pb.append("textes alternatifs incomplets")
    else:
        info = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-i", str(d / "reel.mp4")], capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
        for attendu in ("h264", "yuv420p", "1080x1920", "30 fps", "Audio: aac", "Duration: 00:00:13.5"):
            if attendu not in info:
                pb.append(f"vidéo : {attendu} absent")
    return pb


def main():
    total = 0
    for jour, ident in programme(etat()):
        pb = verifier(ident, jour)
        total += len(pb)
        for m in pb:
            print(f"BLOQUÉ {ident} ({jour:%d/%m}) : {m}")
    print(f"{len(TOUT)} contenus contrôlés, {total} problème(s)")
    return total


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
