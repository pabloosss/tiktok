"""Small scene graph for the short. Y up, +Z toward the viewer."""
import numpy as np
from math import *
from contextlib import contextmanager
from functools import lru_cache

items=[]
I=np.eye(4)
mat=I
def clear():
    global mat
    items.clear()
    mat=I

def transform(pos=(0,0,0),rot=(0,0,0),scale=1):
    if isinstance(scale,(int,float)):scale=(scale,scale,scale)
    a,b,c=map(radians,rot)
    x,y,z=scale
    A,B,C=cos(a),cos(b),cos(c)
    u,v,w=sin(a),sin(b),sin(c)
    return np.array([[x*C*B,y*(C*v*u-w*A),z*(C*v*A+w*u),pos[0]],
        [x*w*B,y*(w*v*u+C*A),z*(w*v*A-C*u),pos[1]],
        [-x*v,y*B*u,z*B*A,pos[2]],[0,0,0,1.]],dtype=float)
@contextmanager
def group(pos=(0,0,0),rot=(0,0,0),scale=1):
    global mat
    old=mat
    mat=old@transform(pos,rot,scale)
    try:yield
    finally:mat=old
def point(p=(0,0,0)):
    return tuple((mat@(*p,1.))[:3])
@lru_cache(None)
def rgb(c):
    glow=c.endswith('!')
    s=c.strip('#!')
    if len(s)==3:s=''.join(a+a for a in s)
    return (*bytes.fromhex(s),float(glow))
def add(typ,pos,size,color,r,rot):
    if type(size) in (float,int):size=(size,)*3
    if tuple(rot)==(0,0,0):
        m=mat.copy();m[:3,3]=(mat@(*pos,1.))[:3]
    else:m=mat@transform(pos,rot)
    items.append((typ,*size,r,*rgb(color),*m[:3].flat))
def box(pos,size,color,r=0,rot=(0,0,0)):add(0,pos,size,color,r,rot)
def ball(pos,size,color,rot=(0,0,0)):add(1,pos,size,color,0,rot)
def cyl(pos,radius,height,color,rot=(0,0,0)):add(2,pos,(radius,height,radius),color,0,rot)
def cone(pos,radiusBottom,radiusTop,height,color,rot=(0,0,0)):add(2,pos,(radiusBottom,height,radiusTop),color,0,rot)
def rod(start,end,radius,color):
    x,y,z=(b-a for a,b in zip(start,end));L=sqrt(x*x+y*y+z*z)
    if L>1e-6:cyl(tuple((a+b)*.5 for a,b in zip(start,end)),radius,L,color,(degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
