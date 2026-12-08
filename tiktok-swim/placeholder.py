from PIL import Image,ImageDraw
import os;os.makedirs('scenes_placeholder',exist_ok=True)
cols=[(20,90,160),(40,150,190),(250,190,90),(240,120,70),(255,210,120)]
for i,c in enumerate(cols):
    im=Image.new('RGB',(1024,1536),c);d=ImageDraw.Draw(im)
    for y in range(1536):d.line([(0,y),(1024,y)],fill=tuple(int(v*(1-y/2600)) for v in c))
    d.ellipse([312,500,712,900],fill=(255,255,255));im.save(f'scenes_placeholder/scene{i+1}.jpg')
