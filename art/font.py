from pathlib import Path
from fontTools import subset
root = Path(__file__).resolve().parent.parent
all_text=' '.join(x.read_text('utf8') for x in (root/'src').iterdir() if x.suffix in ['.css','.js','.html'])
for k in ['ma','zhi']:
 font=subset.load_font(str(root/'art'/'fonts'/(k+'.ttf')),subset.Options())
 options=subset.Options()
 options.flavor='woff2';options.hinting=False
 sub=subset.Subsetter(options)
 sub.populate(text=''.join(sorted(set(i for i in all_text if ord(i)>0x3000))))
 sub.subset(font)
 subset.save_font(font,str(root/'game'/'fonts'/(k+'.woff2')),options)

