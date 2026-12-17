from base import *
from PIL import ImageFilter,ImageEnhance
import json
def blank(w=1024,h=1024,s=2):
 c.resetMatrix();c.clear(0);c.scale(s,s)
def picture(w=1024,h=1024):
 return Image.fromarray(slab.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)[:h,:w].copy())
def texture(im,grain=3,seed=42):
 arr=np.asarray(im).copy()
 r=np.random.default_rng(seed)
 h,w=arr.shape[:2]
 n=r.normal(0,grain,(h,w))
 n+=np.asarray(Image.fromarray(r.normal(0,grain*.8,(h//5,w//3)).astype('float32')).resize((w,h),Image.Resampling.BILINEAR))
 arr[:,:,:3]=np.clip(arr[:,:,:3]+n[:,:,None],0,255).astype('uint8')
 return Image.fromarray(arr)
def cropped(im):
 b=im.getchannel('A').point(lambda i:255 if i>18 else 0).getbbox()
 if b==None:raise Exception("Nothing to paint")
 return im.crop((max(0,b[0]-3),max(0,b[1]-3),min(im.width,b[2]+3),min(im.height,b[3]+3)))
def dump(im,name,maxdim=520,grain=2,quality=91,crop=True):
 if crop:im=cropped(im)
 if maxdim: im.thumbnail((maxdim,maxdim),Image.Resampling.LANCZOS)
 if grain:im=texture(im,grain)
 im.save(OUT/(name+'.webp'),'WEBP',quality=quality,method=4)
 return (im.width,im.height)
def baked():
 for f in (ROOT/'models'/'renders').glob('*.png'):
  im=cropped(Image.open(f).convert('RGBA'))
  im.thumbnail((620,620),Image.Resampling.LANCZOS)
  r,g,b,a1=im.split()
  edge=a1.filter(ImageFilter.MaxFilter(7)); line=Image.new('RGBA',im.size,(14,26,36));line.putalpha(edge)
  im=ImageEnhance.Color(im).enhance(.97)
  im=Image.alpha_composite(line,im)
  dump(im,f.stem,620,4,95)
if __name__=='__main__':baked()

