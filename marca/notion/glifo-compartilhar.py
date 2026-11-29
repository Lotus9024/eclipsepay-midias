# Ícone "rede social" do Time de mídia (mesmo estilo de maleta/pino: glifo flat em gradiente roxo sobre fundo radial escuro).
from PIL import Image, ImageDraw
import numpy as np, sys
N=1024; K=4; W=N*K; out=sys.argv[1]
def glyph():
    m=Image.new('L',(W,W),0); d=ImageDraw.Draw(m); s=K
    L=(318,512); A=(706,286); B=(706,738); r=118; lw=62
    for p in (A,B): d.line([L[0]*s,L[1]*s,p[0]*s,p[1]*s],fill=255,width=lw*s)
    for (x,y) in (L,A,B): d.ellipse([(x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s],fill=255)
    m=m.resize((N,N),Image.LANCZOS); bb=m.getbbox()
    dx=(N-(bb[0]+bb[2]))//2; dy=(N-(bb[1]+bb[3]))//2
    return m.transform((N,N),Image.AFFINE,(1,0,-dx,0,1,-dy),resample=Image.BICUBIC)
def grad(n):
    y,x=np.mgrid[0:n,0:n]*(1024/n); t=np.clip((x+y-350)/1300,0,1)[...,None]
    a=np.array([0xe0,0x40,0xff]); b=np.array([0x8f,0x00,0xf6]); return Image.fromarray((a+(b-a)*t).astype('uint8'))
if __name__=='__main__':
    y,x=np.mgrid[0:N,0:N]; t=(np.clip(np.hypot(x-512,y-512)/724,0,1)**1.3)[...,None]
    c0=np.array([0x25,0x09,0x31]); c1=np.array([8,6,11]); bg=Image.fromarray((c0+(c1-c0)*t).astype('uint8'))
    m=glyph(); img=Image.composite(grad(N),bg,m)
    img.save(out+'/rede-social-midia.png'); img.resize((280,280),Image.LANCZOS).save(out+'/rede-social-midia-280.png')
    g=grad(N).convert('RGBA'); g.putalpha(m); g.save(out+'/rede-social-glifo.png')
