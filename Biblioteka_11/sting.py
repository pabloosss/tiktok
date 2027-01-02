"""Kuba zakłada kamerę w przedpokoju."""
from start import D,W,L,M,sides
from stage import *
from rules import link
from sets3 import _clock,_disc,_plant,_books
from opening import phone
stingkeys='setup wait roar yank'.split()

def room(st,tick=1):
 st.night=.515
 box((0,-.153,0),(12,.303,11),'#764e43')
 for j in range(-9,9):
  box((.645*j,-.036,0),(.629,.083,9),'#96604c' if j%2==0 else '#885349',.002)
 box((0,3.682,.01),(12,.095,9),'#796263')
 for s in sides:
  box((3*s,1.8,0),(.102,3.69,9),'#99776a')
  box((2.29*s,1.83,-.182),(2.58,3.731,.154),'#927565')
  for j in range(8):
   box((s*(1.105+j*.28),1.81,-.093),(.039,3.634,.042),'#765a52')
  box((1.875*s,.084,-.086),(1.939,.168,.135),'#865341')
  box((s*1.086,1.554,0),(.149,3.113,.22),'#503336',.012)
 box((0,3.114,0),(2.311,.121,.22),'#503336',.012)
 box((0,3.438,-.137),(3.735,.511,.117),'#9d7166')
 box((0,1.568,-.68),(2.489,3.195,.021),'#ffdf95!')
 box((0,.027,.483),(1.849,.061,.803),'#46373c',.02)
 _plant(1.59,0,.643,1.358,'#ab6852')
 _clock(-1.658,2.185,.045,.528,D,'#f1deb1!',11,59+tick)
 a=radians(-18+6*int(tick*3.1))
 rod((-1.658,2.185,.184),(-1.658+.427*sin(a),2.185+.427*cos(a),.184),.011,'#f64a3c!')
 _disc(-1.658,2.185,.187,.041,'#ec6742',.028)
 if tick!=0:return
 for y in (.202,1.37):
  box((0,y,2.98),(3.157,.112,.813),'#956347',.033)
 for s in sides:
  box((1.499*s,.76,2.98),(.114,1.398,.77),'#663b39',.021)
 _plant(-.942,1.428,2.87,.653,'#b65143')
 _books(.816,1.428,2.876,['#336665','#85474a','#cb6b36'])

def frontdoor(a=0,b=0,w=0):
 with group((1.016,0,w),(0,56*a,0)):
  with group((-1.016,0,0)):
   box((0,1.526,0),(2.033,3.046,.151),'#653132',.027)
   for s in sides:
    for y,h in ((.61,.989),(2.08,1.74)):
     box((s*.48,y,.079),(.815,h,.056),'#c78d60',.025)
     box((s*.48,y,.11),(.728,h-.081,.03),'#975841',.014)
     box((s*.48,y,.123),(.648,h-.146,.026),'#854939',.014)
   for r,c,z in [(.084,'#d7b78a',.111),(.055,D,.14),(.032,'#537597',.162)]:
    _disc(0,1.905,z,r,c,.048)
   box((-.786,1.252,.133),(.146,.396,.083),'#bc8c5c',.021)
   rod((-.785,1.329,.156),(-.785,1.329,.292),.043,'#e6c898')
   _disc(-.785,1.139,.185,.032,D,.025)
   with group((-.785,1.329,.298),(0,0,-36*b-147*w)):
    box((.138,0,0),(.352,.09,.092),'#dab083',.029)
    return point((.198,.011,.036))

def sting(st,k,u):
 q=easeout(u,.008,.804)
 t=st.t
 if k=='setup':
  room(st,0);frontdoor()
  a=easeout(u,.018,.336);b=ease(u,.405,.736)
  j=len(items)
  st.cast('boy',(-.076+.333*b,0,2.034-.205*b),-4+41*b,.88,'sad',head=(7,-2+55*b,-6+7*b),look=(.193,.197),wave=(4,76))
  m=next(ix for ix in range(j,len(items)) if items[ix][1:4]==(.351,.591,.36))
  del items[m+2:m+4]
  with group((.141+.18*(1-a),1.723+.289*(1-a)+.028*wob(u,.302),2.892-.196*(1-a)),(-8,180,-21*(1-a)-4*wob(u,.302)),1.066):
   phone(False)
   _disc(.092,.18,-.067,.017,'#fa2523!' if u>.552 else '#14102e',.016)
   h=point((-.161,-.103,.04))
  box((.141,1.456,2.934),(.356,.067,.267),D,.019)
  box((.141,1.51,2.983),(.194,.11,.086),D,.014)
  p=(.424,1.202,1.993-.184*b)
  h=tuple(np.array(h)*(1-b)+np.array((.827,.87,1.545))*b)
  link(p,tuple(.81*np.array(h)+.19*np.array(p)),.224,'#ffb309')
  box(h,(.193,.214,.215),'#ffc390',.016)
  st.camera((.043+.101*q,1.683,2.819),2.264-.891*q,11-16*q,12-9*q,-4+7*q,9,focus=2.201-.93*q)
  # reverse wall behind the lens
  return
 w=sum(wob(u,x) for x in (.123,.411,.695)) if k=='wait' else .43*sin(72*u)*sin(pi*u) if k=='roar' else 0
 room(st,min(1,.001+u*1.634) if k=='wait' else 1)
 if k=='wait':
  frontdoor(w=.054*w)
  st.camera((-1.669+.784*q,2.207-.328*q,.146),2.266+1.654*q-.179*w,13-17*q,-2,-6+11*q+3*w,8)
 elif k=='roar':
  frontdoor(w=.033*w)
  a=easeout(u,.08,.42)
  b=ease(u,.478,.937)
  st.cast('boy',(-.435,.065*swing(u,.094,.418),.597+.253*a),-9+61*b,.88,'shock' if b<.225 else 'angry',head=(-6-9*a,13+25*b,4+12*w-9*b),arms=(7+20*a-13*b,21+31*a),wave=(25+38*a-29*b,11+29*a),look=(.431,.62))
  st.camera((-.134-.13*q,1.625-.03*b,.683),3.493-1.304*q+.139*w,-5-9*q,1+3*w,4*w-6+8*q,7)
 else:
  b=ease(u,.082,.281)-ease(u,.659,.892)
  a=ease(u,.286,.891)
  h=frontdoor(a,b)
  j=len(items)
  pos=(-.009+.341*a,.033*abs(sin(a*pi*2)),.723+1.117*a)
  st.cast('boy',pos,218+32*a,.88,'angry',head=(4,4+11*b,8),arms=(6,11),wave=(8,5),walk=.73*sin(a*7))
  m=next(ix for ix in range(j,len(items)) if items[ix][1:4]==(.351,.591,.36))
  del items[m+2:m+4]
  with group(pos,(0,218+32*a,0),.88):shoulder=point((.41,1.347,0))
  link(shoulder,tuple(np.array(h)*.72+np.array(shoulder)*.28),.243,'#ffb309')
  box(h,(.247,.251,.302),'#ffbd91',.023,(0,54*a,-26*b))
  st.camera((h[0]-.044-.743*a,1.341-.117*b+.139*a,h[2]+.057-.677*a),1.477+1.694*a+.161*wob(u,.138),-13-7*a,11-16*a,5+8*b-15*a+4*wob(u,.114),7)
