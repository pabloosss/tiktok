"""Eksportuj postacie i stworzenia do GLB 2.0. Uruchom w katalogu z modułem stefan.py."""
from stefan import Stage,stefan,items,clear
from math import *
import struct,json,numpy as np
from pathlib import Path
def pieces(part):
 typ,a,b,c,r=part[:5]
 if typ==0:
  for axis in range(3):
   for sign in (-1,1):
    for point in (1,):
     order=[axis,(axis+1)%3,(axis+2)%3]
     norms=np.zeros(3);norms[axis]=sign
     verts=np.zeros((4,3))
     for i,(u,v) in enumerate([(-1,-1),(1,-1),(-1,1),(1,1)]):verts[i,order]=(sign,u,sign*v)
     yield verts*np.array([a,b,c])*.5,np.tile(norms,(4,1)),[[0,1,2],[2,1,3]]
  return
 N=20 if max(a,b,c)>1 else 12
 M=N//2 if typ==1 else 1
 v=[];n=[];f=[]
 for j in range(M+1):
  beta=pi*(j/M-.5)
  for i in range(N):
   x=cos(2*pi*i/N);z=sin(2*pi*i/N)
   if typ==1:
    d=(x*cos(beta),sin(beta),z*cos(beta));v.append(tuple(k*l*.5 for k,l in zip(d,(a,b,c))));n.append(tuple(k/l for k,l in zip(d,(a,b,c))))
   else:
    rad=a if j==0 else c
    v.append((rad*x,b*(j-.5),rad*z));n.append((x,(a-c)/b,z))
   if j<M:
    p=j*N+i;q=j*N+(i+1)%N
    if j>0 or typ!=1:f.append([p,p+N,q])
    if j<M-1 or typ!=1:f.append([q,p+N,q+N])
 yield np.array(v),np.array(n),f
 if typ==2:
  for j in (0,1):
   if (a if not j else c)<.00001:continue
   yield np.array(v[j*N:(j+1)*N]),np.tile([0,2*j-1,0],(N,1)),[[0,k+1,k] if j else [0,k,k+1] for k in range(1,N-1)]
def save(filename):
 colors={};data=bytearray()
 g={'asset':{'version':'2.0','generator':'W moim mieście'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':filename.stem}],'accessors':[],'bufferViews':[],'materials':[],'meshes':[{'primitives':[]}]}
 def attr(a,idx=False):
  out=np.asarray(a,dtype='<u4' if idx else '<f4').copy(order='C')
  b=out.tobytes()
  ref=len(g['bufferViews'])
  g['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=len(b),target=34963 if idx else 34962))
  data.extend(b)
  g['accessors'].append(dict(bufferView=ref,componentType=5125 if idx else 5126,count=len(out),type='SCALAR' if idx else 'VEC3',min=out.min(0).reshape(-1).tolist(),max=out.max(0).reshape(-1).tolist()))
  return ref
 for row in items:
  color=row[5:9]
  P,N,F=colors.setdefault(color,([],[],[]))
  m=np.array(row[9:]).reshape(3,4)
  R=m[:,:3]
  inv=np.linalg.inv(R);neg=np.linalg.det(R)<0
  for v,n,f in pieces(row):
   f=np.asarray(f)
   if neg:f=f[:,::-1]
   F.extend((f+len(P)).ravel())
   P.extend(v@R.T+m[:,3]);n=n@inv;n=n/np.linalg.norm(n,axis=1)[:,None];N.extend(n)
 for color,(P,N,F) in colors.items():
  assert len(P)==len(N) and max(F)<len(N) and np.isfinite(P).all() and np.isfinite(N).all()
  rgb=[(x/255)**2.2 for x in color[:3]]
  m=dict(name='RGB_%02X%02X%02X'%color[:3],pbrMetallicRoughness=dict(baseColorFactor=rgb+[1],roughnessFactor=.68,metallicFactor=.02))
  if color[3]:m.update(emissiveFactor=rgb)
  g['materials'].append(m)
  g['meshes'][0]['primitives'].append(dict(attributes={'POSITION':attr(P),'NORMAL':attr(N)},indices=attr(F,True),material=len(g['materials'])-1,mode=4))
 g['buffers']=[dict(byteLength=len(data))]
 meta=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode()
 meta+=b' '*((-len(meta))%4);assert not len(data)%4
 binary=struct.pack('<4sIII4s',b'glTF',2,28+len(meta)+len(data),len(meta),b'JSON')+meta+struct.pack('<I4s',len(data),b'BIN\0')+data
 filename.write_bytes(binary)
 print(filename,len(binary),sum(len(f)//3 for p,n,f in colors.values()))
if __name__=='__main__':
 path=Path('modele');path.mkdir(exist_ok=True)
 for k,name in [('idle','Stefan_Pozeracz'),('pet','Stefan_Towarzysz')]:
  clear();stefan(Stage(1.13),pose=k,s=1.297)
  save(path/(name+'.glb'))
 from bohater import champ
 from atak import cyklop
 from miasto import slime,bunny
 st=Stage(1.13)
 for name,builder in [
   ('Kacper',lambda:st.cast('boy',m='smug',arms=(9,8))),
   ('Mistrz',lambda:champ(st,m='angry',arms=(12,13))),
   ('Cyklop',lambda:cyklop(st,roar=.32)),
   ('Glutek',lambda:slime(st.t)),
   ('Krolik',lambda:bunny(st.t))]:
  clear();builder();save(path/(name+'.glb'))
