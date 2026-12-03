# captions.py - creeaza cate un fisier .txt cu descriere pentru fiecare imagine din "dataset"
from pathlib import Path

TRIGGER = "bzicon"
PREFIX = f"{TRIGGER}, byzantine orthodox icon painting, "
SUFFIX = ", gold leaf background, egg tempera on wood"

DESCRIPTIONS = {
    "img_001": "the Virgin holding the Christ child, dark red robes, worn painted surface",
    "img_002": "Saint George on a white horse slaying a dragon, pale cream background",
    "img_003": "the Presentation in the Temple, figures standing under a ciborium arch",
    "img_004": "Christ in Glory seated inside an oval mandorla, holding an open book, red and green",
    "img_006": "Christ carrying the cross, surrounded by soldiers, rocky landscape",
    "img_007": "the Dormition of the Virgin, apostles around the bed, Christ holding her soul, red buildings",
    "img_009": "the Virgin and Child cheek to cheek, deep red robe",
    "img_010": "wide horizontal icon, Christ and a second seated figure on a bench with a dove above",
    "img_011": "the Virgin and Child enthroned, blue robe, angels in small medallions",
    "img_012": "the Virgin and Child enthroned, red robe, round-topped throne, angels in medallions",
    "img_013_1": "Saint John the Theologian dictating to Prochoros inside a cave",
    "img_013_2": "the Baptism of Christ, rocky landscape with angels",
    "img_013_3": "the Harrowing of Hell, Christ pulling Adam from the tomb, crossed broken gates below",
    "img_013_4": "Saint Nicholas enthroned as a bishop, holding an open book, small scenes in the upper corners",
    "img_014": "Saint George on a grey horse slaying the dragon, red cloak, city in the background",
    "img_015": "Saint Luke the evangelist seated on a throne holding a book, red cushion, small angels",
    "img_016": "Deesis, Christ standing between the Virgin and Saint John the Baptist",
    "img_017": "Saint Nicholas seated as a bishop in red vestments, holding an open book, blue-grey architecture",
}

folder = Path("dataset")
missing = []
for stem, text in DESCRIPTIONS.items():
    if not (folder / f"{stem}.jpg").exists():
        missing.append(stem)
        continue
    (folder / f"{stem}.txt").write_text(PREFIX + text + SUFFIX, encoding="utf-8")

extra = [p.stem for p in folder.glob("*.jpg") if p.stem not in DESCRIPTIONS]
print("Fisiere .txt create:", len(DESCRIPTIONS) - len(missing))
if missing:
    print("LIPSESC imaginile pentru:", ", ".join(missing))
if extra:
    print("Imagini FARA descriere (spune-mi):", ", ".join(extra))