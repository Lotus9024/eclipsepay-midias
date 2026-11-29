# Capa Notion "Time de marketing" da EclipSePay, a partir de marca/banner-time-de-discord.png (mesmo fundo, lua e "EclipSePay").
from PIL import Image, ImageDraw, ImageFont
import numpy as np, sys
src, font, out = sys.argv[1], sys.argv[2], sys.argv[3]
a = np.asarray(Image.open(src).convert('RGB')).astype(float)
H, W = a.shape[:2]
bg = np.repeat(np.median(a[0:95], axis=0)[None], H, axis=0)   # fundo limpo (o original varia só na horizontal)
moon = a[150:290, 805:940]; brand = a[100:150, 1030:1222]
f = ImageFont.truetype(font, 10); 
# acha o tamanho cujo "T" tem a mesma altura do título original (117 px)
size = 10
while True:
    f = ImageFont.truetype(font, size); b = f.getbbox('T')
    if b[3] - b[1] >= 117: break
    size += 1
title = 'Time de marketing'; tb = f.getbbox(title)
tw = tb[2] - tb[0]
gap = 1034 - 931            # lua -> texto, igual ao original
group = (931 - 814) + gap + tw
x0 = (W - group) // 2; dx = x0 - 814
img = bg.copy()
def paste(arr, x, y):
    reg = img[y:y+arr.shape[0], x:x+arr.shape[1]]
    img[y:y+arr.shape[0], x:x+arr.shape[1]] = np.maximum(reg, arr)
paste(moon, 805 + dx, 150); paste(brand, 1030 + dx, 100)
m = Image.new('L', (W, H), 0); tx = 1034 + dx - tb[0]; ty = 163 - tb[1]
ImageDraw.Draw(m).text((tx, ty), title, font=f, fill=255)
mm = np.asarray(m).astype(float)[..., None] / 255
yy = np.clip((np.arange(H) - 163) / (280 - 163), 0, 1)[:, None, None]
col = 245 - (245 - 172) * yy
img = img * (1 - mm) + col * mm
Image.fromarray(np.clip(img, 0, 255).astype('uint8')).save(out, optimize=True)
print(size, tw, dx)
