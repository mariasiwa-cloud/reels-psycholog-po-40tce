import sys, os
from PIL import Image, ImageDraw, ImageFont

SRC = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

W, H = 1080, 1350
PHOTO_H = 850
CREAM = (248, 243, 234)
PETROL = (26, 66, 70)
LAV = (160, 139, 190)
GF = "/usr/share/fonts/truetype/google-fonts/"

def lora(size):
    f = ImageFont.truetype(GF + "Lora-Variable.ttf", size)
    try:
        f.set_variation_by_axes([600])
    except Exception:
        pass
    return f

def pop(size, w="Regular"):
    return ImageFont.truetype(GF + f"Poppins-{w}.ttf", size)

def crop_fill(im, w, h, cx=0.5, cy=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x = int((im.width - w) * cx)
    y = int((im.height - h) * cy)
    return im.crop((x, y, x + w, y + h))

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    return lines

def make(name, photo, cx, cy, head, sub, foot):
    im = Image.open(os.path.join(SRC, photo)).convert("RGB")
    canvas = Image.new("RGB", (W, H), CREAM)
    canvas.paste(crop_fill(im, W, PHOTO_H, cx, cy), (0, 0))
    d = ImageDraw.Draw(canvas)
    y = PHOTO_H + 52
    d.rectangle([70, y, 70 + 64, y + 5], fill=LAV)
    y += 30
    hf = lora(54)
    for ln in wrap(d, head, hf, W - 140):
        d.text((70, y), ln, font=hf, fill=PETROL)
        y += 68
    y += 26
    sf = pop(29)
    for ln in wrap(d, sub, sf, W - 140):
        d.text((70, y), ln, font=sf, fill=(70, 90, 92))
        y += 42
    ff = pop(23, "Medium")
    d.text((70, H - 62), foot, font=ff, fill=PETROL)
    canvas.save(os.path.join(OUT, name + ".jpg"), quality=92)

FOOT = "SENS · ul. Dyrekcyjna 37/47, Wrocław · 888 205 666"

make("A_stres", "IMG_1503-1152x1536.jpeg", 0.5, 0.35,
     "Koniec roku nie zawsze oznacza spokój.",
     "Czasem to po prostu zmęczenie. Porozmawiaj z psychologiem — bez oceniania, we własnym tempie.", FOOT)
make("B_rodzice", "sens-sala-terapii-wroclaw.webp", 0.5, 0.55,
     "Dziecko wybucha emocjami? To nie znaczy, że robisz coś źle.",
     "Wspieramy rodziców i dzieci. Szukamy sposobów, które pasują do Waszego domu.", FOOT)
make("C_adhd", "IMG_1503-1152x1536.jpeg", 0.5, 0.75,
     "„Wiem, co mam zrobić, ale nie mogę zacząć.”",
     "Trudności z organizacją, koncentracją i przeciążeniem? Zacznijmy od rozmowy ze specjalistą.", FOOT)
make("D_gabinet_wynajem", "sens-sala-terapii-wroclaw.webp", 0.5, 0.5,
     "Gabinet do wynajęcia w centrum Wrocławia.",
     "Umeblowany, z poczekalnią, Wi-Fi i klimatyzacją. Od 35 zł/godz. lub stały blok tygodniowy.", "SENS · ul. Dyrekcyjna 37/47 · przy Wroclavii · 888 205 666")
make("E_psychodietetyka", "IMG_1503-1152x1536.jpeg", 0.5, 0.6,
     "Jedzenie ma smakować, a nie stresować.",
     "Psychodietetyka dla dorosłych: spokojna rozmowa o relacji z jedzeniem. Bez oceniania i bez zakazów.", FOOT)
