# Contact sheet: python blender3d/sheet.py "out/*.png" sheet.png
import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1])); n=5; rows=max(1,-(-len(f)//n)); im=Image.new('RGB',(n*324,rows*576))
for j,x in enumerate(f): im.paste(Image.open(x).convert('RGB').resize((324,576)),((j%n)*324,(j//n)*576))
im.save(sys.argv[2]); print(len(f),'pictures')
