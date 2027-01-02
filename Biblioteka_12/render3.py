from model import *
import ctypes as ct
from PIL import Image
from pathlib import Path
lib=ct.CDLL(str(Path(__file__).with_name('film.so').resolve()))
lib.drawframe.argtypes=[ct.c_int,ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_void_p]
lib.drawframe.restype=None
def render(cam=(0,1.55,4.35),target=(0,1.43,0),w=432,fov=54,roll=0,focus=None,night=0,dof=12):
    h=w*16//9;f=h*.5/tan(radians(fov/2));roll=radians(roll)
    if focus==None:focus=dist(cam,target)
    args=np.array([*cam,*target,f,roll,focus,night,dof],np.float32)
    objects=np.array(items,np.float32)
    out=np.empty((h,w,3),np.uint8)
    lib.drawframe(w,h,args.ctypes.data,objects.ctypes.data,len(items),out.ctypes.data)
    return Image.fromarray(out)
