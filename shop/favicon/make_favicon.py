"""s.ntus.info の favicon v1.0.0（2026-12-05）。元のロゴ（白い NT マーク、透過）を、ヘッダーと同じ濃い緑 #2d3b35 の正方形の中央に白で置く。
使い方: python3 make_favicon.py <元の favicon.ico>  → favicon.ico（16〜256）と ntm_favicon_48/96/144/192/512.png"""
import sys
from PIL import Image
im=Image.open(sys.argv[1]);im.size=(256,256);im=im.convert('RGBA')
a=im.getchannel('A');mark=a.crop(a.getbbox())
S=1024;bg=Image.new('RGBA',(S,S),(45,59,53,255));w=int(S*0.60);h=int(mark.height*w/mark.width)
m=mark.resize((w,h),Image.LANCZOS);bg.paste(Image.new('RGBA',(w,h),(255,255,255,255)),((S-w)//2,(S-h)//2),m)
for s in (48,96,144,192,512): bg.resize((s,s),Image.LANCZOS).convert('RGB').save(f'ntm_favicon_{s}.png',optimize=True)
bg.resize((180,180),Image.LANCZOS).convert('RGB').save('apple-touch-icon_180.png')
bg.resize((256,256),Image.LANCZOS).save('favicon.ico',sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
