import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC=sys.argv[1]; OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
W,H=1080,1350; PHOTO_H=850
CREAM=(248,243,234); PETROL=(26,66,70); LAV=(160,139,190)
GF="/usr/share/fonts/truetype/google-fonts/"
def lora(s):
    f=ImageFont.truetype(GF+"Lora-Variable.ttf",s)
    try: f.set_variation_by_axes([600])
    except Exception: pass
    return f
def pop(s,w="Regular"): return ImageFont.truetype(GF+f"Poppins-{w}.ttf",s)
def crop_fill(im,w,h,cx=.5,cy=.5):
    r=max(w/im.width,h/im.height)
    im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy)
    return im.crop((x,y,x+w,y+h))
def wrap(d,t,f,mw):
    lines,cur=[],""
    for wd in t.split():
        x=(cur+" "+wd).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: lines.append(cur); cur=wd
    lines.append(cur); return lines
def make(name,photo,cx,cy,head,sub,foot):
    im=Image.open(os.path.join(SRC,photo)).convert("RGB")
    c=Image.new("RGB",(W,H),CREAM); c.paste(crop_fill(im,W,PHOTO_H,cx,cy),(0,0))
    d=ImageDraw.Draw(c); y=PHOTO_H+52
    d.rectangle([70,y,134,y+5],fill=LAV); y+=30
    hf=lora(54)
    for ln in wrap(d,head,hf,W-140): d.text((70,y),ln,font=hf,fill=PETROL); y+=68
    y+=26; sf=pop(29)
    for ln in wrap(d,sub,sf,W-140): d.text((70,y),ln,font=sf,fill=(70,90,92)); y+=42
    d.text((70,H-62),foot,font=pop(23,"Medium"),fill=PETROL)
    c.save(os.path.join(OUT,name+".jpg"),quality=92)
FOOT="SENS · ul. Dyrekcyjna 37/47, Wrocław · 888 205 666"
make("A_stres","IMG_1503-1152x1536.jpeg",.5,.35,"Koniec roku nie zawsze oznacza spokój.","Czasem to po prostu zmęczenie. Porozmawiaj z psychologiem — bez oceniania, we własnym tempie.",FOOT)
make("C_adhd","IMG_1503-1152x1536.jpeg",.5,.75,"„Wiem, co mam zrobić, ale nie mogę zacząć.”","Trudności z organizacją, koncentracją i przeciążeniem? Zacznijmy od rozmowy ze specjalistą.",FOOT)
make("E_psychodietetyka","IMG_1503-1152x1536.jpeg",.5,.6,"Jedzenie ma smakować, a nie stresować.","Psychodietetyka dla dorosłych: spokojna rozmowa o relacji z jedzeniem. Bez oceniania i bez zakazów.",FOOT)
