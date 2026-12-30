"""Podgląd modeli oraz eksport kolejnych klatek animacji PNG."""
import argparse
from math import sin
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import modele as m

# Wysokość środka modelu, odległość kamery, odchylenie w poziomie.
SIZES = {
    "nightkeeper": (1.51, 4.55, -12), "dog": (.32, 1.22, -26),
    "cake": (.99, 2.64, -8), "toyball": (0, .80, -23),
    "wardrobe": (2.16, 6.56, -4), "heart": (.08, 3.41, -11),
    "bed": (1.27, 6.7, -23),
    "monster": (3.05, 8.86, -13), "guardian": (1.65, 4.94, -12),
    "wolf": (1.41, 5.88, 42), "guard": (1.28, 3.87, -16),
    "slime": (.79, 2.25, -11), "baby": (.83, 2.54, -12),
    "sword": (.48, 2.06, -15), "wood": (.48, 2.06, -15),
    "shield": (.02, 1.76, -16), "bracelet": (.004, .82, -11),
    "watch": (.14, 1.01, -5), "key": (-.26, 1.37, -16),
    "radio": (.41, 1.29, -18), "coins": (.04, 1.02, -19),
    "parcel": (.31, 1.50, -21), "bag": (.05, 1.34, -11),
    "cash": (.09, 1.06, -23), "slipper": (.10, 1.09, -23),
    "drill": (.26, 1.10, -31), "webcam": (.01, 1.13, -21),
}


def thumbnail(name, t, size=384):
    m.clear()
    if name == "ceiling":
        # Spod sufitu patrzymy prawie pionowo do góry. Przesunięcie Z ustala górę kadru.
        m.box((0, .094, 0), (7, .18, 7), "#28466a!")
        m.demo(name, t)
        return m.render((0, -4.18, .001), (0, 0, 0), w=size, h=size,
                        fov=46, night=.2, roll=-16, dof=0)
    y, d, angle = SIZES.get(name, (1.25, 3.52, -13))
    prop = name in m.PROPS
    # Wspólne neutralne tło ułatwia porównanie materiałów i proporcji.
    m.box((0, y, -d), (6*d, 5*d, .08), "#15233c!")
    if not prop:
        m.box((0, -.087, 0), (18, .16, 18), "#263950")
    with m.group(rot=(0, angle+5*sin(2*t), 0)):
        m.demo(name, t)
    return m.render((0, y+d*(.29 if prop else .13), d), (0, y, 0),
                    w=size, h=size, fov=46, dof=0)


def catalogue(folder):
    folder.mkdir(parents=True, exist_ok=True)
    names = m.CHARACTERS + m.PROPS
    width, height, cols = 288, 326, 6
    sheet = Image.new("RGB", (width*cols, height*((len(names)+cols-1)//cols)), "#101a2e")
    text = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=20)
    for i, name in enumerate(names):
        x, y = width*(i%cols), height*(i//cols)
        tile = thumbnail(name, .4, 540).resize((270, 270), Image.Resampling.LANCZOS)
        sheet.paste(tile, (x+9, y+9))
        text.text((x+width/2, y+299), name, font=font, anchor="mm", fill="#f3f6ff")
    sheet.save(folder / "katalog.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=m.CHARACTERS + m.PROPS)
    parser.add_argument("--frames", type=int, default=1)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--size", type=int, default=512)
    parser.add_argument("--out", type=Path, default=Path("podglad"))
    args = parser.parse_args()
    if args.fps < 1 or args.frames < 1 or not 32 <= args.size <= 4096:
        parser.error("fps i frames muszą być dodatnie, a size od 32 do 4096")
    if args.model is None:
        catalogue(args.out)
        print(args.out / "katalog.png")
        return
    folder = args.out / args.model
    folder.mkdir(parents=True, exist_ok=True)
    for i in range(args.frames):
        thumbnail(args.model, i/args.fps, args.size).save(folder / f"{i:05d}.png")
    print(folder)


if __name__ == "__main__":
    main()
