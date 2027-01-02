"""Klatka schodowa, transmisja Kuby i spotkanie przy windzie."""
from stage import *
from start import home,hallway,flat
from opening import recol
from sets3 import _disc,_plant,_star
from lesny import beast
from rules import link
from math import *
gold='#ffc145';ink='#151d30';brass='#a87136';lit='#ffe08a!';sides=(-1,1)
def stereo(t):
 box((0,.055,0),(.592,.418,.259),ink,.066)
 for i in sides:
  box((.261*i,.063,.029),(.05,.313,.232),'#4d5164',.023)
  box((.169*i,.301,-.011),(.047,.154,.06),'#10182b',.014)
 box((0,.38,-.01),(.375,.054,.096),'#3b3e50',.023)
 for j in [1,-1]:
  x=.125*j
  for i,(r,c) in enumerate([(.116,'#252938'),(.108,'#dbc790'),(.099,'#252329'),(.088,'#545566'),(.061,ink),(.029,'#838188')]):
   _disc(x,.019,.132+i*.008+.004*sin(39*t+i),r,c,.021)
 for j in range(5):box((-.133+j*.041,.186,.139),(.028,.009+.019*abs(cos(21*t+j)),.014),'#32fac5!')
 _disc(.144,.187,.142,.017,'#ff4328!',.024)
def mitten(t):
 box((0,.016,.027),(.418,.311,.379),'#753d3b',.116)
 ball((0,.163,.077),(.51,.481,.393),'#9d573c')
 for i in range(-1,2):
  x=.171*i;y=.391-.045*abs(i)
  ball((x,y,.121),(.218,.264,.296),'#ac694c',(0,0,-12*i))
  ball((x,y+.131,.14),(.083,.175,.094),'#ffe3bd',(0,0,-14*i))
  ball((x,y,.245),(.124,.118,.068),'#f1a181')
 ball((0,.165,.252),(.287,.206,.051),'#f7b190')
 ball((-.205,.122,.127),(.211,.244,.24),'#8f4735',(0,0,22))
 for j in range(6):box((-.154+j*.059,-.027,.206),(.017,.041,.016),'#ffb985',.008,(0,0,22))
def mayor(st,pos=(0,0,0),r=0,m='shock',h=(0,0,0),arms=(0,0),wave=(9,5),walk=0,voice=0,look=(0,0),glove=0,props=True):
 t=st.t;z=len(items)
 hs=st.cast('director',pos,r,1.08,m=m,head=h,arms=arms,wave=wave,walk=walk,voice=voice,look=look)
 recol(z,{'#243553':'#293956','#263650':'#203047','#c42e4c':'#b02829','#42363e':'#483744','#8b7378':'#d6ccc5'})
 with group(pos,(0,r,0),1.08):
  for j in range(-5,6):
   _disc(j*.056,1.062+.0134*j*j,.245,.031,gold if j%2 else brass,.027)
  _disc(0,1.026,.256,.108,brass,.036)
  _disc(0,1.026,.284,.094,gold,.025)
  _star(0,1.031,.312,.062,'#fff4bf')
 if not props:return hs
 with group(hs[0],(3,r+10,-12+5*sin(7*t)),.926):
  with group((-.04,-.267,.236)):stereo(t)
 with group(hs[1],(-7,r-5,glove),1.03):mitten(t)
 return hs
def building(st,deep=0):
 st.night=.384
 box((0,-.116,1),(14,.22,29),'#485769')
 for j in range(-4,5):
  for i in range(-5,4):box((j,.004,i*1.41),(.984,.019,1.39),'#666675' if (i+j)%2==0 else '#696c7e')
 for s in sides:
  box((s*3.296,2,0),(.12,5,21),'#c4b799')
  box((s*3.209,.803,0),(.088,1.63,21),'#2b645f')
  box((s*3.189,1.63,0),(.113,.087,21),'#b8904d')
  for j in range(-2,3):
   z=j*4
   with group((s*3.177,0,z),(0,-s*90,0)):flat(j%2==0,0,-1)
   box((s*3.083,2.597,z-1.433),(.157,.609,.224),ink,.023)
   box((s*2.995,2.597,z-1.433),(.082,.492,.184),lit,.018)
 box((0,2.1,-7.12),(7,4.4,.15),'#223344')
 for i in (-1,0,1):
  box((1.335*i,2.414,-6.999),(1.289,2.65,.098),'#3a5278!',.046)
  for j in range(4):
   box((1.311*i+(j%2-.5)*.49,1.34+.428*(j//2),-6.902),(.278,.225,.043),'#ffd480!' if (i+j)%3==0 else '#727f9a!')
 box((0,4.201,0),(7.025,.126,25),'#8d8891')
 for i in range(-3,4):
  box((0,4.077,i*3),(1.089,.107,.404),'#52483f',.02)
  box((0,3.994,i*3),(.961,.084,.307),'#ffeab3!',.018)
 if not deep:
  box((0,.024,.021),(1.823,.038,1.07),'#7a4c38',.02)
  for side in sides:
   box((0,.05,.391*side),(1.756,.015,.039),'#b79e67')
   box((side*.779,.05,0),(.041,.016,.796),'#b79e67')
def lift(st,opening=1,pressed=False):
 st.night=.289
 box((0,-.15,0),(16,.291,26),'#415160')
 for x in range(-5,6):box((x,-.013,3),(.988,.051,12),'#657181')
 # Metal cabin, warm reflections and diffused ceiling lighting
 box((0,2.388,-2.76),(4.03,4.94,.271),'#79574c')
 for j in range(-5,6):
  box((.327*j,2.331,-2.571),(.308,4.685,.151),'#a67b61' if j%2==0 else '#9c7156')
 box((0,4.706,-1.7),(3.513,.135,3.322),'#ffdf97!')
 for side in sides:
  x=side*1.711
  box((x,2.329,-1.356),(.186,4.818,2.606),'#64483d')
  for j in range(4):
   box((x-.11*side,2.329,-.547-j*.51),(.072,4.702,.462),'#aa8163')
   if j%2==0:box((x-.17*side,2.309,-.616-j*.499),(.054,4.303,.042),'#ffb560!')
  rod((1.46*side,1.24,-2.47),(1.46*side,1.24,-.17),.053,'#ffe9b3')
  for i in range(3):box((side*.944+1.929*side,2.54,.034+i*.016),(2.62,5.233,.134),'#36585b' if i==0 else '#92968a')
  box((side*2.94,.865,.176),(2.638,1.704,.089),'#3d716d')
  box((side*2.94,1.75,.172),(2.629,.061,.168),'#ac8c55')
  box((side*1.601,2.29,.085),(.211,4.59,.316),'#202b39',.032)
  box((side*1.546,2.304,.244),(.065,4.581,.069),'#b4b8bd')
  with group((side*(.759+1.524*opening),2.244,-.073)):
   box((0,0,0),(1.508,4.605,.14),'#4c576d',.021)
   box((0,.013,.047),(1.429,4.513,.081),'#8492a1')
   for j in range(3):box((-.606*side+.046*j*side,0,.101),(.021,4.447,.014),'#586374')
   for j in range(2):box((.521*side+.071*j*side,0,.097),(.029 if j else .069,4.425,.012),'#a3abb4')
 box((0,6.835,0),(10,3.575,.29),'#495463')
 box((0,4.872,0),(9,.72,.44),'#77847f')
 box((0,4.455,.069),(3.38,.162,.26),'#182d39')
 box((0,4.84,.261),(.841,.422,.155),ink,.041)
 for r in sides:box((.085*r,4.832,.346),(.072,.301,.02),'#ff9051!',.01,(0,0,-45*r))
 box((1.976,1.517,.253),(.446,.871,.119),'#283449',.041)
 box((1.976,1.517,.33),(.378,.804,.051),'#abb4bd',.029)
 for j in range(2):
  y=1.374+.325*j
  _disc(1.976,y,.368,.145,ink)
  _disc(1.976,y,.394,.12,'#ffc45c!' if pressed and j==0 else '#586d7b')
  _disc(1.976,y,.421,.089,'#122c45')
  if j==0:
   for s in sides:
    box((1.976+.039*s,y,.448),(.018,.087,.014),lit)
    box((1.976,y+.049*s,.449),(.082,.019,.014),lit)
  else:box((1.976,y,.449),(.025,.105,.021),lit)
 box((0,.037,.041),(3.067,.083,.349),'#9ea4a9')
def finale(st,k,u):
 q=easeout(u,.036,.847);b=ease(u,.136,.819);t=st.t;v=st.lip
 if k in ['mayor','speaker','paw','live','flee']:
  building(st,k=='flee')
  if k=='flee':
   z=-2.733+4.4*u;w=sin(15*u)
   mayor(st,(-.491+1.336*b,.036+.153*abs(w),z),17+35*b,'shock',(2,-54+48*q,7*w),(22,46),(11,69+21*w),w,glove=-13*w)
   st.cast('boy',(-.34,.038,-4.094),18,.88,'angry',arms=(4,62),wave=(23,72))
   st.cast('dad',(1.143,.047,-4.145),-3,1.07,'smug',head=(-6,6+14*u,4),arms=(26,4))
   st.camera((-.414+.917*u,1.375,z),6.817-2.612*q,4+10*b,7-14*b,5*sin(u*8),6)
   return
  h=mayor(st,(0,.037,.022),3,'smug' if k=='mayor' and u<.24 else ('sad' if k=='live' else 'shock'),
      (5+3*sin(t*9),2-11*sin(5*u),-3+7*b),(8,11),(42+25*b if k=='speaker' else 24,74+15*sin(8*u) if k=='paw' else 95-28*q if k=='mayor' else 81),glove=-18+12*sin(10*u))
  if k=='mayor':
   a=ease(u,.01,.546);f=ease(u,.565,.97)
   st.camera((-.04, .527+1.041*a+.309*f,.047),3.136+1.866*a-2.423*f,6-12*q,11-13*q,8-13*b,8)
  elif k=='live':st.camera((.029,1.613,.215),5.337-.861*u,1.7,3+u,0,6)
  elif k=='speaker':
   x,y,z=h[0];st.camera((x-.042,y-.188,z+.207),2.121-.782*q,-16+13*q,11-5*u,6-13*q,9,focus=1.937-.782*q)
  else:
   x,y,z=h[1];st.camera((x-.075,y+.191,z+.108),1.964+.442*b,18-21*u,-8+14*b,-7+11*q,7,focus=1.882+.431*b)
 elif k=='button':
  a=ease(u,.05,.65)-ease(u,.67,1)
  lift(st,0,u>.626)
  with group((2.36-.341*a,1.034+.122*a,1.359-.866*a),(4,7,31)):
   box((.262,-.421,.038),(.39,1.039,.419),'#3a435e',.05)
   with group((0,0,0),(41,22,-9),.793):mitten(t)
  st.camera((2.07-.09*q,1.421,.484),1.689-.361*q,-34+11*q,7,-7+11*q,8,focus=1.67-.379*q)
 elif k in ['slide','reveal','giant','shake','correct','raise','end']:
  a=ease(u,.21,.9) if k=='slide' else 1-ease(u,.051,.66) if k=='end' else 1
  lift(st,a,True)
  shake=sin(u*15)*sin(pi*u) if k=='shake' else 0
  emotion='angry' if k in ['giant','slide','reveal'] else 'smug' if k in ['raise','end'] else 'idle'
  g=12+8*ease(u,.22,.517) if k=='giant' else 5+7*sin(7*u) if k=='correct' else 10-10*b if k=='raise' else 3
  beast(st,(0,.03,-1.219),-4,1,emotion,(g,-4+31*shake,4+3*sin(7*u)+4*shake),voice=v,pose='point' if k=='raise' else 'explain' if k=='correct' else 'idle',u=easeout(u,.03,.68))
  if k=='slide':
   st.camera((.062,2.517+.282*q,.023),6.327-.63*b,2-5*u,3-5*q,5-9*q,7)
  if k=='reveal':
   mayor(st,(-1.123,.036,1.372),165,'sad',(-16-19*b,9,6),wave=(27,18),glove=13)
   st.camera((-.377+.343*b,1.709+.813*b,.292),7.623-1.556*q,-4+11*u,7-16*b,-6+11*b,8)
  if k=='giant':
   st.camera((0,3.032,-.347),4.561-1.691*q,3-6*q,-13-3*u,6-9*q,8)
  if k=='shake':
   st.camera((0,3.067,-.436),3.933-.497*u,9-17*u,-4-4*u,4*sin(8*u),7)
  if k=='correct':
   st.camera((.114,2.81,-.543),5.464-.983*q,-12+15*u,-6,-5+8*b,8)
  if k=='raise':
   f=easeout(u,.376,.701)
   st.camera((.157-.114*f,2.715+.503*f,-.394),4.791-2.096*f+.183*wob(u,.507),9-8*f,-7-2*q,6-11*f,7)
  if k=='end':
   mayor(st,(-1.154+.481*b,.029,1.317),17,'shock',(-15+12*a,26-41*b,6+7*b),wave=(21,65),glove=-13)
   st.camera((-.214-.211*b,2.254-.281*b,.558),6.639-1.616*q,6-8*q,3+7*q,4-6*q,6)
 else:
  building(st,1)
  if k=='deal':
   st.cast('dad',(-.093,.037,.47),8,1.07,'smug',head=(7*sin(11*u),-3-7*b,7-14*b),arms=(3,14),wave=(15,44+39*b),voice=v)
   st.cast('boy',(-1.159,.027,.194),32,.88,'smile',head=(-12+9*b,5,6))
   st.camera((-.209,1.761,.539),4.509-2.326*q,14-23*u,1-6*q,5-8*q,9)
   return
  jump=swing(u,.14,.56) if k=='scream' else 0
  sh=0 if k=='dodge' else sin(44*u)
  mayor(st,(0,.036+.142*jump,-.021),7,'smile' if k=='dodge' and u>.318 else 'sad' if k in ('panic','beg') else 'shock',
        (-12+8*b+3*sh if k!='dodge' else 8*sin(11*u),-11+16*sin(6*u),-8+5*sh+5*b),(31+31*jump,8+27*b),(14+39*jump,89+9*sh if k=='beg' else 17+36*jump),voice=v,glove=-20+9*sh)
  if k=='scream':st.camera((.013,1.757+.118*jump,.058),3.739-1.636*q,-13+13*u,11+5*q,7-16*jump,6)
  elif k=='panic':st.camera((.009,1.727,.141),4.365-1.411*q,14-26*u,17-10*q,6-11*b,8)
  elif k=='beg':st.camera((.047,1.89,.231),2.862-.879*q,-9+8*q,14-6*q,3-9*q,8)
  else:st.camera((-.013,1.717,.253),4.215-.844*q,15-11*q,7,2-6*q,8)
