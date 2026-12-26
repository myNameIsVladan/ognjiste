# uvećani isječci međupoložaja, za poređenje
from PIL import Image
D='renderi/snimci/mjerenje/'
a,b,c,d=[Image.open(D+f'rac_u{x}.jpg') for x in ('2.5','47.5','122.5','287.5')]
o=Image.new('RGB',(1440,1200)); o.paste(a.crop((0,60,720,460)),(0,0)); o.paste(b.crop((720,60,1440,460)),(720,0)); o.paste(b.crop((0,60,720,460)),(0,400)); o.paste(c.crop((720,60,1440,460)),(720,400)); o.paste(d.crop((0,60,720,460)),(0,800)); o.paste(d.crop((720,60,1440,460)),(720,800)); o.save(D+'_d1.jpg',quality=90)
import os
if os.path.exists(D+'tel_u1.2.jpg'):
    I=[Image.open(D+f'tel_u{x}.jpg').crop((0,560,1170,1420)).resize((720,529)) for x in ('2.5','47.5','122.5','287.5')]
    o=Image.new('RGB',(1440,1058)); [o.paste(i,(k%2*720,k//2*529)) for k,i in enumerate(I)]; o.save(D+'_d2.jpg',quality=90)
