from PIL import Image
import numpy as np
from pathlib import Path
for p in Path('图稿').glob('*.png'):
 a=np.asarray(Image.open(p).convert('RGB'),dtype=float)
 h,w=a.shape[:2]
 print(p.name,w,h,end='  ')
 for axis,n in [(1,4 if p.stem=='00' else 2),(0,1 if p.stem=='00' else 3)]:
  v=np.abs(np.diff(a,axis=axis)).mean(axis=(1-axis,2))
  for k in range(1,n):
   i0=round(a.shape[axis]*k/n)-37
   ix=v[i0:i0+74].argsort()[-1::-1][:3]+i0
   print([f'{i+1}={int(v[i])}' for i in ix],end=' ')
 print()
