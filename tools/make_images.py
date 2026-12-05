import json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PAL = {'O':'#c05d89','b':'#fbbcd3','s':'#f09fbf','L':'#f9a9c6','l':'#eb8cb0','w':'#fdd0e1',
       'R':'#f8d18c','r':'#e3b265','B':'#c6abeb','o':'#9a7bcf','h':'#e6daf9'}
g = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'sprite.json')))
GH, GW = len(g), len(g[0])
FONT = '../assets/fonts/JaoSeptember.ttf'

def sprite(px):
    im = Image.new('RGBA', (GW*px, GH*px), (0,0,0,0))
    d = ImageDraw.Draw(im)
    for y in range(GH):
        for x in range(GW):
            c = g[y][x]
            if c: d.rectangle([x*px, y*px, x*px+px-1, y*px+px-1], fill=PAL[c])
    return im

def bg(w, h):
    im = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / max(1, h-1)
        r = int(255 + (251-255)*t); gg = int(252 + (233-252)*t); b = int(250 + (243-250)*t)
        d.line([(0,y),(w,y)], fill=(r,gg,b))
    glow = Image.new('RGB', (w,h), (255,255,255))
    m = Image.new('L', (w,h), 0)
    ImageDraw.Draw(m).ellipse([w*0.1, -h*0.5, w*0.9, h*0.85], fill=120)
    im.paste(glow, (0,0), m.filter(ImageFilter.GaussianBlur(w//10)))
    return im

def hearts(im, spots):
    d = ImageDraw.Draw(im, 'RGBA')
    for (x, y, r, col) in spots:
        pts = []
        for i in range(60):
            t = i/59*2*math.pi
            hx = 16*math.sin(t)**3
            hy = -(13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t))
            pts.append((x + hx*r/16, y + hy*r/16))
        d.polygon(pts, fill=col)

# ── OG card 1200x630 ──
W, H = 1200, 630
og = bg(W, H)
hearts(og, [(120,110,34,(240,160,190,90)),(1080,140,26,(198,171,235,95)),
            (170,530,22,(243,210,126,110)),(1050,520,30,(240,160,190,80)),
            (980,300,16,(198,171,235,80)),(240,330,14,(243,210,126,90))])
sp = sprite(13)
sp = sp.resize((int(sp.width*.92), int(sp.height*.92)), Image.NEAREST)
sh = Image.new('RGBA', sp.size, (0,0,0,0))
sh.paste((170,90,130,70), (0,0), sp)
og.paste(sh.filter(ImageFilter.GaussianBlur(14)), (140, H//2 - sp.height//2 + 20), sh.filter(ImageFilter.GaussianBlur(14)))
og.paste(sp, (128, H//2 - sp.height//2), sp)

d = ImageDraw.Draw(og)
f_big = ImageFont.truetype(FONT, 86)
f_sub = ImageFont.truetype(FONT, 42)
f_mono = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 23) \
    if __import__('os').path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf') else f_sub
TX = 560
d.text((TX, 196), 'ของขวัญพิเศษ', font=f_big, fill='#b94f7c')
d.text((TX, 300), 'สำหรับเธอ',    font=f_big, fill='#b94f7c')
d.text((TX, 412), 'เปิดดูได้เลยนะ', font=f_sub, fill='#d98aaa')
d.text((TX, 480), 'A GIFT MADE JUST FOR YOU', font=f_mono, fill='#c7a06d')
og.save('../assets/og.png', optimize=True)

# ── icon 512x512 ──
S = 512
ic = Image.new('RGBA', (S,S), (0,0,0,0))
m = Image.new('L', (S,S), 0)
ImageDraw.Draw(m).rounded_rectangle([0,0,S-1,S-1], radius=112, fill=255)
back = bg(S, S)
ic.paste(back, (0,0), m)
sp2 = sprite(13)
sc = int(S*0.78 / max(sp2.width, sp2.height) * 1000)/1000
sp2 = sp2.resize((int(sp2.width*sc), int(sp2.height*sc)), Image.NEAREST)
ic.paste(sp2, ((S-sp2.width)//2, (S-sp2.height)//2 + 6), sp2)
ic.save('../assets/icon.png', optimize=True)
ic.resize((180,180), Image.LANCZOS).save('../assets/icon-180.png', optimize=True)
print('og', Image.open('../assets/og.png').size,
      'icon', Image.open('../assets/icon.png').size)
