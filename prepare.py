# prepare.py - pregateste imaginile din "raw" si le salveaza in "dataset"
# 1) taie marginile uniforme (negru / alb / gri)
# 2) micsoreaza imaginile mari la maxim 1024 px pe latura lunga
# Nu deformeaza imaginile si nu modifica fisierele din "raw".
from pathlib import Path
from PIL import Image, ImageChops

RAW = Path("raw")
OUT = Path("dataset")
MAX_SIDE = 1024
TOLERANCE = 40  # cat de diferit de fundal trebuie sa fie un pixel ca sa conteze

OUT.mkdir(exist_ok=True)

def corner_color(img):
    w, h = img.size
    s = 5
    patches = [
        img.crop((0, 0, s, s)), img.crop((w - s, 0, w, s)),
        img.crop((0, h - s, s, h)), img.crop((w - s, h - s, w, h)),
    ]
    cols = [p.resize((1, 1), Image.BOX).getpixel((0, 0)) for p in patches]
    spread = max(max(c[i] for c in cols) - min(c[i] for c in cols) for i in range(3))
    avg = tuple(sum(c[i] for c in cols) // 4 for i in range(3))
    return avg, spread

files = sorted(list(RAW.glob("*.jpg")) + list(RAW.glob("*.jpeg")) + list(RAW.glob("*.png")))
if not files:
    print("Nu am gasit imagini in folderul raw.")

for f in files:
    img = Image.open(f).convert("RGB")
    w, h = img.size
    note = []
    bg, spread = corner_color(img)
    if spread <= TOLERANCE:
        diff = ImageChops.difference(img, Image.new("RGB", img.size, bg)).convert("L")
        mask = diff.point(lambda p: 255 if p > TOLERANCE else 0)
        box = mask.getbbox()
        if box:
            l, t, r, b = box
            inset = 2
            box = (l + inset, t + inset, r - inset, b - inset)
            area = (box[2] - box[0]) * (box[3] - box[1])
            if area >= 0.5 * w * h and box[2] > box[0] and box[3] > box[1]:
                if box != (0, 0, w, h):
                    img = img.crop(box)
                    note.append("margini taiate")
            else:
                note.append("TRIM SARIT (zona prea mica) - verifica manual")
    else:
        note.append("colturi diferite - nu am taiat nimic")
    if max(img.size) > MAX_SIDE:
        img.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
        note.append("micsorata")
    if min(img.size) < 512:
        note.append("ATENTIE: prea mica")
    img.save(OUT / (f.stem + ".jpg"), "JPEG", quality=95)
    print(f"{f.name}: {w}x{h} -> {img.size[0]}x{img.size[1]}  {', '.join(note)}")

print("Gata. Imagini in dataset:", len(list(OUT.glob('*.jpg'))))