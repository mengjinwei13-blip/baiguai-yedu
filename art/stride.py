from paint import *
from actors import hunter
def bake():
 board=Image.new('RGB',(1100,600),'#ddb980')
 for i in range(12):
  seed(45)
  blank(900,760,2)
  hunter(232,366,1,step=i*pi/6)
  frame=picture(900,760)
  dump(frame,'stride'+str(i),470,1.9,92,False)
  tile=frame.resize((227,194),Image.Resampling.LANCZOS)
  board.paste(tile,(i%4*275+22,i//4*200),tile)
 board.save(ROOT/'qa/stride.jpg',quality=93)
if __name__=='__main__':bake()
