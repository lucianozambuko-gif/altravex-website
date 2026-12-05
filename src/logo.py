from PIL import Image
import sys
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
px = im.load(); w,h = im.size
# make near-white transparent with soft edge
for y in range(h):
    for x in range(w):
        r,g,b,a = px[x,y]
        l = (r+g+b)/3
        if l > 245: px[x,y]=(r,g,b,0)
        elif l > 200:
            px[x,y]=(r,g,b,int(255*(245-l)/45))
bbox = im.getbbox(); im = im.crop(bbox)
print(im.size, bbox)
im.save(out+"/logo-full.png")
# monogram only: left part up to gap before wordmark
W,H=im.size
cols=[any(px2[3]>20 for px2 in [im.getpixel((x,y)) for y in range(0,H,2)]) for x in range(W)]
# find first long gap
gap=0;start=None
for x,c in enumerate(cols):
    if not c:
        gap+=1
        if gap>25 and start is None: start=x-gap
    else: gap=0
mono=im.crop((0,0,start+2,H)); mono=mono.crop(mono.getbbox()); mono.save(out+"/logo-mark.png"); print("mark",mono.size)
# white version
wh=im.copy(); p=wh.load()
for y in range(wh.size[1]):
    for x in range(wh.size[0]):
        r,g,b,a=p[x,y]; p[x,y]=(255,255,255,a)
wh.save(out+"/logo-full-white.png")
