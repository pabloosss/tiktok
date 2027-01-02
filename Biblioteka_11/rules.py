from stage import *
from sets3 import _disc
def link(a,b,r,c):
 x,y,z=np.subtract(b,a)
 box(tuple((np.array(a)+b)/2),(r,dist(a,b)+r*.614,r),c,.021,(degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
