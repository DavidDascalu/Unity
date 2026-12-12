"""Assemble week 4 into 'AI video editor/export/', posting order, each with a '- descriere.txt' note. Reels are added when their mp4 exists."""
import json, os, shutil, subprocess, glob
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
P = json.load(open(os.path.join(HERE, "posts.json"), encoding="utf-8")); C = json.load(open(os.path.join(HERE, "captions.json"), encoding="utf-8"))
RC = json.load(open(os.path.join(HERE, "reel_captions.json"), encoding="utf-8"))
REEL = {"y1": ("Marti 15 dec", "JURNAL", "REEL Jumatate de portie"), "y2": ("Joi 17 dec", "JURNAL", "REEL Cauta online cu AI"),
        "y3": ("Sambata 19 dec", "PLAN", "REEL Camara de acasa")}
WK = "Saptamana 4 (14-20 dec)"
KEYS = ["L14_P1", "L14_P2", "Ma15_P1", "Ma15_P2", "y1", "Mi16_P1", "Mi16_P2", "J17_P1", "J17_P2", "y2",
        "V18_P1", "V18_P2", "S19_P1", "S19_P2", "y3", "D20_P1", "D20_P2"]
def note(path, day, time, kw, kind, cap, extra=""):
    open(path, "w", encoding="utf-8").write(f"{day.upper()} · ora {time} · {kind}" + (f" · cuvânt-cheie: {kw}" if kw else "") + f"\n\n{extra}DESCRIERE (copiaz-o în Instagram):\n\n{cap}\n")
X = os.path.join(REPO, "AI video editor", "export", WK)
if os.path.isdir(X): shutil.rmtree(X)
os.makedirs(X); lines = []; pending = []
for n, k in enumerate(KEYS, 1):
    if k.startswith("y"):
        day, kw, title = REEL[k]; time = "19:30"; name = f"{n:02d} - {day} - {title}"; src = os.path.join(HERE, "reels", f"{k}.mp4")
        if os.path.exists(src):
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", os.path.join(X, name + ".mp4")], check=True)
        else: pending.append(name)
        note(os.path.join(X, name + " - descriere.txt"), day, time, kw, "REEL 9:16, 60 fps, cu voce", RC[k])
    else:
        p = P[k]; day, time, kw, title = p["day"], p["time"], p["kw"], p["title"]; name = f"{n:02d} - {day} - {title}"
        src = sorted(glob.glob(os.path.join(HERE, "render", f"{k} - slide *.png"))); multi = len(src) > 1
        for i, s in enumerate(src, 1): shutil.copy(s, os.path.join(X, f"{name} - slide {i}.png" if multi else f"{name}.png"))
        note(os.path.join(X, name + " - descriere.txt"), day, time, kw, f"CARUSEL ({len(src)} slide-uri)" if multi else "IMAGINE", C[k],
             f"Urcă slide 1 → {len(src)} în ordine, într-o singură postare.\n\n" if multi else "")
    lines.append(f"  {n:02d}. {day}, {time}: {title}" + (f" ({kw})" if kw else ""))
open(os.path.join(X, "00 - CITESTE-MA.txt"), "w", encoding="utf-8").write(
    f"{WK.upper()}\n\nÎn fiecare zi 2 postări, iar din 2 în 2 zile și un reel.\nLângă fiecare material e un fișier „- descriere.txt” cu ziua, ora, cuvântul-cheie și descrierea.\n\n"
    + "\n".join(lines) + ("\n\nReel-uri încă în lucru: " + ", ".join(pending) + "." if pending else "") + "\n\nCuvinte-cheie cu răspuns automat în DM: JURNAL, PLAN, ETICHETA, IDEI.\n")
print(WK, len(KEYS), "pending:", pending)
