"""Kamienny most pod bramą. Ujęcia wejścia, strażnik, ucieczka i ryglowanie."""
from stage import *
from bank import grandpa
from earth import brother
from opening import recol
import actors_r6 as ac
from sets3 import _star,_disc
underkeys='inferno arrive devil pass find hero rescue key crowd hug warn lock'.split()
obs='#211839'; violet='#41346a'; ink='#130f26!'; ruby='#ed3542'; metal='#78517a'
og='#ff6822!'; core='#ffeb78!'; au='#f9b425'; brass='#ae5232'; white='#fff4d9!'
def chain(a,b,bend=.32,sec=16):
 def coord(i):
  f=i/sec
  return tuple(x+(y-x)*f-(bend*4*f*(1-f) if j==1 else 0) for j,(x,y) in enumerate(zip(a,b)))
 for j in range(sec):
  p,q=coord(j),coord(j+1)
  mid=[(x+y)*.5 for x,y in zip(p,q)]
  rod(p,q,.037 if j%2 else .053,obs)
  if j%2==0:
   ball(mid,(.146,.146,.106),metal)
   box(mid,(.052,.051,.112),obs)
@lru_cache(None)
def terrain():
 n=len(items)
 for j in range(12):
  with group(rot=(0,30*j,0)):
   for y,h,c in [(2,8,'#ec3f39!'),(8,5,'#bc2145!'),(14,7.5,'#89194b!'),(22,9,'#421938!')]:
    box((0,y,-23),(12.66,h,.12),c)
   for i in range(-2,3):
    a=9.318*j+21*i;h=2+7*(.5+.5*cos(a));x=i*2.39
    box((x,h*.5-1,-16+sin(a)),(3.47,h+2,2.77),('#470e36!','#6c1942!')[i%2],.06,(3,19,10*sin(3*a)))
    cone((x,h-.6,-16+sin(a)),1.54,.04,4.2,'#580d38!',(5,0,9*cos(9*a)))
   for i in (-1,1):
    a=j*7+i;h=2+5*(.5+.5*sin(a))
    with group((i*1.72,-.2,-11+.72*sin(7*a))):
     box((0,h*.5-1,0),(2.14,h+1.93,2.67),obs,.05,(0,7,0))
     box((0,h-.23,0),(2.55,.61,2.92),'#4a1b47',.08)
     if a%3:
      for x,w,c in [(-.274,.75,'#fe3215!'),(-.083,.434,og),(.018,.138,core)]:
       box((x,h*.5-.71,1.533+x*.17),(w,h+1.43,.321),c,.04)
     else:
      for m in (-1,0,1):
       cone((m*.73,h+.56,0),.55,.043,2.84-(m*m),violet,(0,5,-12*m))
 for side in (-1,1):
  for j in range(-4,5):
   z=j*2.559;x=(5.23+1.226*cos(j*19.433))*side
   h=1.27+.966*cos(j*2.3)+(.854 if j%2 else 0.)
   for a in range(3):
    v=h*(.82+.46*cos(15*a))
    box((x+side*.44*a,v*.5-1,z+.8*a),(.95,v+1,1.16),('#33204d','#511c4a',obs)[a],.07,(7,28,5*side))
   if j%2:cone((x,h*.68+.21,z-.12),.57,.013,1.55,obs,(4,22,18*side))
   else:box((x-side*.447,.51*h-1,z),(.125,h+.8,.199),og)
  for z in (-6.7,-2.36,2.02,6.42):
   x=side*1.732
   box((x,.048,z),(.405,1.636,.412),obs,.031)
   for y,c in [(.65,metal),(.73,og),(.81,metal),(.91,obs)]:
    box((x,y,z),(.476,.089,.467),c,.016)
   cone((x,1.292,z),.25,.006,.739,obs)
   if z<6:chain((x,.718,z),(x,.72,z+4.4),.546,16)
   box((x*.631,-.816,z),(.665,1.3,.767),obs,.051)
  for z in (-9.8,-7.2):
   chain((side*2.59,6.58,z),(side*8.01,2.519,z+2),1.187,18)
  box((side*1.53,-.147,0),(.085,.061,16),og)
  box((side*1.533,-.389,0),(.069,.06,16),ruby)
 for i in range(-10,11):
  z=i*.769
  for s in (-1,1):
   box((.765*s,-.239,z),(1.524,.462,.758),[obs,'#392247','#432957','#342143'][abs(8*i+47*s+i*i)%4],.037)
   box((1.411*s,.001,z),(.21,.045,.748),metal,.009)
   if i%2:box((1.431*s,.028,z),(.094,.021,.325),og)
 for j in range(17):
  x=5.76*sin(j*91.283);z=-8.5+.32*j;y=4+2.03*cos(j*3.58);w=.3+sin(j*3.01)**2
  box((x,y,z),(w,.71*w,.94*w),violet,.055,(44,59*j,25))
  box((x,y-.08,z),(.66*w,.05,.956*w),ruby,0,(24,59*j,25))
 res=tuple(items[n:]);del items[n:];return res
def hell(st):
 t=st.t;st.night=-11.-t
 items.extend(terrain())
 for side in (-1,1):
  for j in range(5):
   z=-7.55+3.46*j;x=side*(3.52+cos(7*j))
   p=(t*.533+j*.367+side*.39)%1.
   h=.51+3.83*sin(pi*p)**4
   for f,c,r in [(1.,og,.249),(.68,core,.125)]:
    cone((x,-1.053+h*f*.47,z),r,.003,h*f,c,(sin(5*t+j)*6,0,6*side))
   for n in range(8):
    a=side*9.11+j*7.9+n*5.333;q=(t*(.13+.06*cos(a))+a)%1
    xx=side*(1.71+3.74*(.5+.5*sin(a)))+.55*sin(t*2+a)
    y=-.9+6.84*q
    sz=.026+.039*sin(pi*q)**2
    box((xx,y,z+.9*cos(a)),(sz,1.93*sz,sz),[og,core,ruby][n%3],.0,(t*91,a*53,43*sin(a+t*3)))
def framegate(t,p=1,gold=True,z=-3.8):
 # Twin sliding doors and a luminous pointed arcade
 with group((0,0,z)):
  edge=au if gold else '#de3041'
  fire=core if gold else og
  body='#fff2ca' if gold else obs
  box((0,1.819,-.609),(3.616,3.719,.219),'#fff4be!' if gold else '#ff5e25!')
  for s in (-1,1):
   box((1.817*s,1.727,0),(.556,3.56,.63),body,.068)
   box((1.817*s,1.66,.333),(.38,2.958,.157),edge,.028)
   box((1.817*s,1.66,.427),(.065,2.854,.041),fire)
   box((s*1.541,1.716,.04),(.09,3.474,.442),fire)
   for y in (.22,.457,3.291,3.479):box((1.827*s,y,.03),(.743,.207,.957),edge,.026)
   cone((s*1.815,4,.075),.364,.02,.932,edge,(0,0,-12*s))
   with group((s*(.811+1.58*p),0,-.183)):
    box((0,1.764,0),(1.625,3.538,.224),'#fbb032' if gold else '#931433',.031)
    box((0,1.747,.106),(1.289,3.267,.098),'#ffe37a' if gold else '#c62839',.074)
    for n in (-1,1):box((n*.72,1.743,.161),(.058,3.414,.086),fire,.01)
    for y in (.61,2.909):box((0,y,.172),(1.59,.102,.127),brass,.019)
    _disc(-s*.449,1.54,.206,.144,edge,.178)
    for n in (-1,1):box((0,1.746,.191),(.76,.753,.121),edge,.023,(0,0,45*n))
    _star(0,1.743,.256,.324,fire)
   for j in range(5):
    angle=radians(18*j+9);X=1.816*cos(angle);Y=1.801*sin(angle)
    box((s*X,3.496+Y,0),(.56,.617,.683),body,.028,(0,0,s*(18*j+9)))
    box((s*X,3.496+Y,.356),(.291,.611,.084),edge,.026,(0,0,s*(18*j+9)))
  for j in range(10):
   y=3.502+.148*j;w=2*sqrt(max(.001,1.61**2-(.148*j)**2))
   box((0,y,-.172),(w,.174,.039),fire)
  _disc(0,4.085,.211,.551,body,.388)
  _star(0,4.134,.45,.421,edge,5,t*12)
def goblin(st,pos=(0,0,0),yaw=0,a=1,arms=(0,0),wave=(0,0),head=(0,0,0),speech=0):
 t=st.t;v=sin(t*5)
 with group(pos,(0,yaw,0),1.08):
  start=len(items)
  ac.person('director',t,'sad',0,0,(0,0),(0,0,0),arms,wave,0)
  del items[next(j for j in range(start,len(items)) if items[j][1:4]==(1.055,1.005,.9)):]
  recol(start,{'#ffbe96':'#e43245','#243553':'#1f1633','#263650':'#211638','#492b31':'#1e1930','#c42e4c':au})
  for s in (-1,1):
   box((s*.193,1.271,.22),(.141,.523,.056),'#481d48',.019,(0,0,-s*28))
   ball((s*.086,1.416,.271),(.192,.128,.081),ruby,(0,0,-s*9))
   ball((.117*s,1.051,.235),.062,au)
  ball((0,1.413,.31),.103,brass)
  _star(.291,1.288,.265,.072,core)
  with group((0,1.861+.021*v,.025),head,.79):
   box((0,0,0),(1.201,1.022,.991),'#fc4650',.228)
   for s in (-1,1):
    cone((s*.626,.009,.097),.151,.009,.445,'#ce2439',(0,0,-s*69))
    ac._strand([(.397*s,.39,-.07,.19),(.589*s,.607,-.108,.156),(.635*s,.82,-.125,.099),(.566*s,1.063,-.103,.004)],'#231830')
    cone((s*.591,.752,-.109),.134,.12,.054,au,(0,0,-13*s))
    box((.34*s,.421,.223),(.376,.187,.404),'#2d1738',.089,(0,13*s,12*s))
    x=s*.208+.036*cos(t*4)
    if blink(t)>.71:ac._curve(x,.036,.51,.189,.04,.019,ink)
    else:
     ball((x,.038,.5),(.145,.213+.06*a,.056),ink)
     ball((x-.009,.074,.535),.036,white)
    ac._curve(s*.217,.21+.045*a,.503,.21,.023,.027,ink)
    box((s*.217,.259+.029*a,.516),(.244,.069,.061),'#2e1127',.023,(0,0,s*(-19*a+3)))
   box((0,.445,.311),(.692,.221,.365),ink,.106,(0,0,-7))
   ball((.013,.475,.431),(.55,.149,.213),'#421a44',(0,0,-6))
   h=.101+.128*speech+.046*a
   box((0,-.216,.496),(.321,h,.045),ink,.022)
   for s in (-1,1):cone((s*.088,-.212+h*.26,.529),.003,.039,.096,white,(4,0,7*s))
   if h>.166:ball((0,-.21-h*.36,.526),(.132,.043,.012),'#ff7970!')
   cone((0,-.516,.25),.027,.151,.321,ink,(-18,0,0))
   if a>.56:
    y=.231-.39*((t*.765)%1)
    ball((.443,y,.477),(.074,.131,.066),'#6bdeff!')
  ac._strand([(.11,.805,-.1,.058),(.751,.566,-.18,.065),(1.067,.811,-.34,.039),(1.26,.62+.116*v,-.189,.028)],ruby)
  cone((1.315,.631+.116*v,-.2),.129,.006,.242,ruby,(21,0,-97))
def _rescue(st,x,z,i,m,v):
 s=[.617,.648,.546,.671,.608][i%5]
 n=len(items);t=st.t
 w=sin(10*t+i)
 st.cast(['mom','bully','pj','mom','bully'][i%5],(x,.011,z),v,s,m,arms=(12,3),head=(-12+6*w,8*sin(4*t+i),4*w),walk=w)
 recol(n,{'#dd3764':['#09ce9f','#ad359e','#ac5cb1','#fc8fb3','#3d9ae3'][i%5],'#1849b2':'#2779df','#711f27':'#48211f' if i%2 else '#955118'})
 with group((x,2.77*s+.034*sin(t*4+i),z),(4*sin(t*5+i)+5,37*i+8*t,11*cos(t*4+i)),s):
  for j in range(13):
   a=j*pi/8;b=(j+1)*pi/8
   rod((.483*cos(a),0,.483*sin(a)),(.483*cos(b),0,.483*sin(b)),.042,'#ffb514!')
   rod((.483*cos(a),.024,.483*sin(a)),(.483*cos(b),.024,.483*sin(b)),.022,core)
  for j in [0,1]:box((.31+.087*j,.061*j,-.31+.132*j),(.063,.115,.092),core,0,(35*j,19,44))
def _key(p,u):
 with group(p,(1,-8+9*sin(6*u),-16+6*sin(8*u))):
  box((0,.121,.113),(.092,1.097,.091),au,.014)
  box((-.019,.121,.16),(.034,1.097,.032),core,.009)
  for j in range(2):box((.071,-.263-.127*j,.116),(.199,.091,.087),au,.019)
  for j in range(12):
   a=j*pi/6;b=(j+1)*pi/6
   rod((.175*cos(a),.718+.175*sin(a),.115),(.175*cos(b),.718+.175*sin(b),.115),.052,au)
   rod((.175*cos(a),.718+.175*sin(a),.155),(.175*cos(b),.718+.175*sin(b),.155),.022,core)
  _star(0,.718,.119,.1,white,5,u*122)
def _paper(hand,a):
 with group(hand,(12,2,-14+a*8),.9):
  box((0,.061,.211),(.519,.693,.037),'#fffdf9',.011)
  for i in range(5):box((-.033,.322-i*.069,.234),(.277+.082*sin(12*i),.024,.01),'#79536a')
  _disc(.093,-.126,.238,.098,ruby,.019)
  _star(.093,-.126,.257,.069,white)
def underworld(st,k,u):
 hell(st)
 t=st.t;q=easeout(u,.01,.907);v=sin(t*5);a=ease(u,.051,.591)
 if k=='inferno':
  framegate(t,0,False,-5.7)
  goblin(st,(0,0,-4),4,.3)
  st.camera((0,.422,-2.61-1.339*q),16.912-9.014*q,37-44*q,52-45*q,-11+16*q,3)
 elif k=='arrive':
  rise=ease(u,.008,.422)
  framegate(t,rise,True,-2.61)
  # Pozostaw miejsce za progiem na wyjście dziadka.
  for j in range(len(items)-1,-1,-1):
   if items[j][5:9]==rgb('#fff4be!'):
    del items[j];break
  box((0,1.958,-4.336),(4.257,4.421,.197),'#fff4be!')
  for i in [-1,1]:
   box((i*1.704,1.573,-3.583),(.34,3.825,1.84),'#ffdf84!')
   box((i*1.573,1.573,-3.126),(.056,3.869,.16),au)
  box((0,3.637,-3.517),(3.477,.199,1.847),'#fff4be!')
  h=ease(u,.228,.962)
  hs=grandpa(st,(0,.02,-3.212+3.449*h),-5+11*h,1,'sad',walk=sin(u*18)*swing(u,.25,1),head=(1,22*sin(8*u),-6*v),wave=(31,9))
  _paper(hs[0],v)
  st.camera((0,1.58,-2.435+2.525*h),6.31-2.499*q,11-13*u,3-4*u,3-4*u,8)
 elif k=='devil':
  goblin(st,(0,.02,0),-14+12*q,a,(9+39*q,12+25*q),(13+27*q,23+33*q),(6-13*a,7*v,-7*sin(6*u)),st.lip)
  st.camera((0,1.837+.181*q,0),4.392-1.745*q,-4+13*u,3+6*u,-5+8*q,10)
 elif k=='pass':
  framegate(t,ease(u,.171,.873),False,-2.415)
  goblin(st,(-.749,.014,-.497),14+36*q,.735,(8,18+66*q),(9+15*q,26+9*q),(8-16*a,36*a,5*v),st.lip)
  st.camera((-.52+.697*a,1.588,-.381-.975*ease(u,.47,1)),4.927+2*swing(u,.05,.731)-.138*ease(u,.59,1),-13+16*q,-1+4*q,6-8*q,6)
 elif k=='find':
  motion=easeout(u,.013,.563);reach=ease(u,.412,.851)
  grandpa(st,(0,.016,-1.23+1.298*motion),-21+19*q,1,'shock' if u<.763 else 'sad',head=(7-16*q,19*motion-8*reach,2+5*v),look=(.22,.415),walk=(1-motion)*sin(u*23),arms=(7,8),wave=(9,13+79*reach))
  st.camera((0,1.39+.325*q,-1.026+1.243*motion),5.176-2.619*q,-16+31*u,-8+14*q,3-7*u,9)
 elif k in ['rescue','key','hero']:
  framegate(t,1,True,-3.596)
  lift=ease(u,.026,.594)
  if k=='key':
   hs=brother(st,(0,.018,.104),-7+16*q,m='smile',head=(5,-6*v,4*v),arms=(7,5),wave=(12,68+39*q))
   _key(hs[1],u)
   st.camera((.395+.136*q,1.823+.164*q,.351),3.051-1.093*q,16-8*u,-3+11*q,6-11*q,12,focus=2.81-1.091*q)
  else:
   if k=='rescue':z=-2.815+2.449*u
   else:z=-.366+1.042*u
   for j in range(6):
    d=z-1.21-.88*(j//2)+.09*(j%2)
    if d< -3.706:continue
    _rescue(st,(-1)**j*(.622+.476*ease(d,-3.221,-.613)),d,j+1,'scared' if d<-1.68 else 'sad',(-1)**j*11)
   walk=sin(9*t)
   hs=brother(st,(.346,.017,z),-8+8*q,m='smile' if k=='hero' or u>.517 else 'sad',head=(14-19*q if k=='hero' else 19*q,-23*(1-q) if k=='hero' else -23*q,-5+2*v),arms=(6,7),wave=(6+21*walk,(23+63*lift if k=='hero' else 18)-21*walk),walk=walk)
   _key(hs[1],u)
   start=len(items)
   girl=st.cast('mom',(-.81,.018,z+.015),2,.622,m='smile' if k=='hero' else 'scared',head=(-12-11*q,13+17*q,7*v),walk=-walk,arms=(11,151),wave=(13,9+21*walk))
   recol(start,{'#dd3764':'#09ce9f','#711f27':'#48211f'})
   with group((-.805,1.689+.018*v,z+.013),(3,21,6),.638):
    for j in range(14):
     a0=j*pi/8;b=(j+1)*pi/8
     rod((.483*cos(a0),0,.483*sin(a0)),(.483*cos(b),0,.483*sin(b)),.052,'#ffb514!')
     rod((.483*cos(a0),.034,.483*sin(a0)),(.483*cos(b),.034,.483*sin(b)),.021,core)
   if k=='rescue':
    st.camera((-.227-.014*q,1.469-.263*q,z),6.692-2.712*q,17-19*u,-6+11*q,4-7*q,9)
   else:
    st.camera((.068+.122*q,1.437+.118*q,z+.08),6.153-1.174*q,-7+11*u,-8+13*q,4-7*q,8)
 elif k=='crowd':
  framegate(t,1,True,-3.596)
  for j in range(6):
   d=(j//2)*1.043
   z=-1.064+u*2.452-d+(j%2)*.24
   sn=(-1)**j
   _rescue(st,sn*(.582+.58*ease(z,-3.44,-.514)),z,j,'scared' if z<-1.65 else 'sad',sn*12)
  st.camera((0,1.348+.103*q,.02),6.928-1.114*q,-14+27*u,32-24*q,-4+7*q,6)
  hs=brother(st,(0,.018,.533+.677*u),-12+22*q,m='sad',head=(-6+9*q,7*v,4*v),arms=(7,7),wave=(18+9*a,19+28*a),walk=.76*sin(t*8),voice=st.lip)
  _key(hs[1],u)
 elif k=='hug':
  framegate(t,1,True,-3.54);h=ease(u,.02,.518)
  for j in range(3):_rescue(st,[-.912,1.044,.718][j],-3.52+.59*j+.93*u,j,'smile',0)
  x=1.145-.793*h
  grandpa(st,(-x,.019,-.053*h),57+18*h,1,'smile' if h<.91 else 'laugh',head=(4,-32+4*h,-9*h),wave=(41+39*h,61+17*h),arms=(18,13),walk=sin(21*u)*(1-h))
  brother(st,(x,.018,.025),-58-11*h,m='smile' if h<.81 else 'sleep',head=(15*h,31+3*h,-14*h),wave=(46+27*h,39+51*h),arms=(17,6),walk=-sin(21*u)*(1-h))
  st.camera((0,1.516+.179*q,.167),5.951-2.379*q,-19+36*u,6+14*q,4-7*q,10)
 elif k=='warn':
  b=ease(u,.09,.476);ang=-25+33*q
  hs=brother(st,(0,.017,0),ang,m='sad',head=(-7-22*b+12*ease(u,.65,.95),-7+18*b,-7+3*v),arms=(6,33+125*b),wave=(84,8+11*v),voice=st.lip,look=(.41,1))
  with group(hs[0],(-11,-15,-17)):
   box((-.06,.201,.054),(.278,.592,.089),obs,.037)
   box((-.06,.2,.102),(.259,.543,.018),'#67c7eb',.009)
   _disc(-.116,.374,.121,.047,ink)
  st.camera((.04+.164*q,1.872+.219*q,.1),3.485-.678*q,-14+27*u,7-22*b,4-9*b,10)
 elif k=='lock':
  a=ease(u,.02,.47)
  framegate(t,1-a,False,-.95)
  c=ease(u,.41,.76)
  for sign in (-1,1):
   box((.7*sign,1.352,-.687),(.273,.52,.396),metal,.048)
   for yy in (1.184,1.517):_disc(.692*sign,yy,-.461,.052,au)
  box((1.1*(1-c),1.352,-.539),(1.96,.171,.161),au,.028)
  box((.363+1.1*(1-c),1.352,-.389),(.221,.244,.191),ruby,.039)
  grandpa(st,(1.911-1.11*c,.011,.056),-164,1,'angry',head=(17,-23,4),arms=(5,3),wave=(4,86))
  st.camera((.087+.293*q,1.371,-.482),5.831-2.759*q,-8-11*q,6+7*q,4-8*q+5*wob(u,.725),9)
