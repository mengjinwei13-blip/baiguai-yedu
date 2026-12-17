from paint import *
from actors import hunter
def bake(n):
 seed(45);blank(1370,1240,2);hunter(355,550,1.4,suit=n);dump(picture(1370,1240),'look'+str(n),570,2,94)
 for i in range(12):
  seed(45);blank(900,760,2)
  hunter(232,366,1,step=i*pi/6,suit=n)
  dump(picture(900,760),'walk'+str(n)+'_'+str(i),359,1.5,91,False)
if __name__=='__main__':
 from multiprocessing import Pool
 with Pool(3) as p:p.map(bake,range(1,5))
 im=Image.new('RGB',(1460,300),'#efdeab')
 for i in range(5):
  a0=Image.open(OUT/(('look'+str(i) if i else 'hero')+'.webp'))
  a0.thumbnail((270,264));im.paste(a0,(i*290+8,278-a0.height),a0)
 im.save(ROOT/'qa/costumes.jpg',quality=92)

