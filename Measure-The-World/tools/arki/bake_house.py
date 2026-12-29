"""Paints the outside walls of the build pictures in the first colour of the clock. python bake_house.py SRC OUT CLOCK.json"""
import sys,json,shutil,os,numpy as np,cv2
from orbit_house import tint
S,O=sys.argv[1:3];c=json.load(open(sys.argv[3]))['paints'][0][1];os.makedirs(O,exist_ok=True)
for a,b in(('slab','slab'),('block4','block4'),('block','block8'),('block11','block11'),('block24','block24'),('plaster','plaster')):shutil.copy(f'{S}/{a}.png',f'{O}/{b}.png')
for k in range(6):
    p=cv2.imread(f'{S}/h{k}.png',-1).astype(np.float32);m=cv2.imread(f'{S}/mask{max(3,k)}.png',-1);m=m[...,1:2]*(m[...,3:]/255.)/255;a=np.maximum(p[...,3:],1)/255
    p[...,:3]=np.clip(tint(p[...,:3]*a,m,c)/a,0,255);cv2.imwrite(f'{O}/h{k}.png',p.round().astype(np.uint8))
print('done')
