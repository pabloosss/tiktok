"""Opening scenes: the street ordinance and a classroom drawing."""
from stage import *
from sets3 import _clock,_disc,_room,_plant,_books,_star
from town_r6 import _tree,_lamp
import actors_r6 as ac
W='#fff7e6';RED='#ff1935!';SUN='#ff9206!';INK='#142146';SL='#3C5581';SIL='#bde7ff';DK='#193767'

def sign(x,y,z,sz=1,angle=0):
 with group((x,y,z),(0,angle,0),sz):
  cyl((0,-1.57,-.092),.056,3.04,SL)
  _disc(0,0,-.045,.745,INK,.118)
  _disc(0,0,.022,.713,RED,.06)
  _disc(0,0,.056,.575,'#fff8ea!',.028)
  for s in (-1,1):
   box((s*.128,.315,.094),(.397,.093,.027),INK,.023,(0,0,-s*44))
  box((0,.313,.094),(.097,.284,.031),INK,.013)
  ball((0,-.134,.099),(.957,.473,.048),INK)
  ball((0,-.134,.123),(.78,.367,.05),W+'!')
  _disc(0,-.127,.158,.178,INK,.018)
  _disc(-.052,-.057,.174,.047,W+'!',.016)
  box((0,0,.202),(1.282,.114,.035),RED,.014,(0,0,-47))

def facade(i,floors=4,opening=0):
 wall=['#ffb386','#51afbc','#ffaa4b','#799ee1','#db6663'][i%5]
 accent=[SL,DK,'#a13e39','#603f71','#404572'][i%5]
 h=3+floors*2.7
 box((0,h/2,-1.8),(5.38,h,3.6),wall,.05)
 box((0,h,-1.75),(5.55,.214,3.9),W)
 box((0,h+.25,-1.75),(5.49,.387,3.8),accent)
 box((-.96,h+.683,-1.35),(.8,.65,.86),wall)
 box((0,1.35,0),(5.19,2.7,.32),accent)
 for j in range(-2,3):
  box((j,.96,.16),(.93,1.77,.066),'#326184')
  box((j,2.202,.16),(.93,.49,.068),'#73bbd6')
  box((j-.255,1.3,.215),(.09,.674,.022),'#7cafcd',0,(0,0,-17))
 box((0,2.7,0),(5.5,.18,.72),W)
 for r in range(floors):
  y=4.08+r*2.7
  for x in (-1.25,1.25):
   box((x,y,.028),(1.95,1.94,.16),W,.035)
   box((x,y,.12),(1.72,1.7,.039),'#295381')
   for s in [-1,1]:
    box((x+s*.43,y,.155),(.74,1.46,.032),('#ffd081!' if (i+r+int(s))%3==0 else '#74cedf'))
   box((x,y,.196),(.093,1.58,.11),W)
   box((x,y-.97,.118),(2.12,.15,.46),W,.014)
   for j in range(3):
    with group((x,y+.91-j*.546,.24),(24+opening,0,0)):
     box((0,0,.406),(2.03,.089,.852),accent,.018)
     box((0,-.017,.819),(2.063,.09,.078),SIL,.021)
   for s in [-1,1]:box((x+s*.996,y+.109,.229),(.045,1.715,.077),SL)
  box((0,y+1.31,0),(5.394,.094,.134),W)

@lru_cache(None)
def street_cache(awning):
 start=len(items)
 box((0,-.281,0),(78,.34,90),'#4a5470')
 for j in range(-12,10):box((0,-.104,1.88*j),(.08,.013,1.04),W)
 for s in [-1,1]:
  box((s*5.8,-.091,0),(5.6,.18,60),'#adb6c5')
  for j in range(-19,18):
   box((s*3,.0,1.*j),(.272,.093,.989),'#ffedcb',.01)
   for r in range(3):box((s*(3.74+r*1.22),-.019,j), (1.209,.039,.991),'#adb4c6' if (j+r)%2 else '#bbbccd',.006)
  for j in range(-3,3):
   with group((s*6.92,0,j*5.44),(0,-90*s,0)):facade(s*j+2,3+(j+3)%3)
  for j in [-15,-9,-3,3,9]:
   if s>0 or not awning:_tree(s*3.92,j,1.10+sin(j)*.25,j*17)
   elif j<-1:_lamp(-3.21,j,1.23)
  if awning:
   for j in range(-5,5):
    x=s*5.385;z=j*3.02
    with group((x,3.32,z),(0,0,14*s)):
     box((0,0,0),(3.38,.13,3.06),'#164668')
     for h in range(6):
      col=('#43a0c0','#368cae')[h%2]
      box((0,.061,(h-2.5)*.505),(3.361,.042,.502),col)
     box((0,-.096,0),(2.2,.078,.187),'#ffefa7!',.025)
     box((0,-.12,-1.46),(3.36,.136,.12),SL)
    box((s*3.782,1.49,z-1.46),(.153,2.98,.158),DK,.025)
    box((s*3.734,2.903,z),(.23,.331,3.1),'#17a0ac')
    box((s*3.726,2.784,z),(.258,.056,3.1),'#ffc142!')
 for j in [-1,0,1]:
  with group((j*5.41,0,-19)):facade(j+2,2+(j+4)%2)
 cached=tuple(items[start:]);del items[start:];return cached

def car(st,x,z,col,spin=0):
 with group((x,0,z)):
  box((0,.594,0),(2.15,.62,3.82),col,.16)
  box((0,1.061,-.316),(1.82,.74,2.151),'#305371',.092)
  box((0,1.533,-.296),(1.851,.146,2.157),col,.071)
  with group((0,1.18,.927),(-27,0,0)):
   box((0,0,0),(1.939,.80,.104),col,.046)
   box((0,0,.058),(1.784,.69,.072),'#87ccdf',.036)
   box((0,.156,.118),(1.8,.44,.066),'#0c1730',.032)
   for s in (-1,1):
    box((s*.386,-.282,.117),(.654,.033,.024),SL,.011,(0,0,-5))
    box((-.6+s*.084,.144,.158),(.052 if s==-1 else .131,.431,.012),'#2d4265',.006,(0,0,-29))
  box((0,.319,1.859),(2.02,.18,.15),DK,.06)
  box((0,.538,1.891),(.920,.223,.09),INK,.042)
  for q in range(-2,3):box((q*.161,.537,1.946),(.049,.163,.047),SIL,.02)
  box((0,.327,1.953),(.64,.126,.037),W,.013)
  for s in [-1,1]:
   box((s*.746,.658,1.878),(.443,.212,.142),'#ffe885!',.058)
   box((s*1.065,1.044,.747),(.27,.177,.177),col,.056)
   for side in (-1,1):
    with group((s*1.051,.34,side*1.117),(0,0,90)):
     cyl((0,0,0),.434,.195,INK)
     cyl((0,-s*.105,0),.271,.048,SIL)
     for b in range(3):box((0,-s*.13,0),(.098,.033,.547),SL,0,(0,spin+60*b,0))
def police(st,u):
 q=easeout(u,.01,.45);p=ease(u,.231,.522)
 x=.957-.314*q;z=-.40+.232*q
 with group((x,0,z),(0,-18,0),1.121):
  idx=len(items)
  ac.person('bully',st.t,'angry',.63*swing(u,.25,.7),0,(-.7,-.7),(5+3*p,-10,-5),(0,8),(0,21))
  # Refit left upper arm to the boy's head.
  del items[idx+24:idx+28]
  colswap={rgb('#1849b2'):rgb('#204571'),rgb('#ebf6ff'):rgb('#264777')}
  for j,row in enumerate(items[idx:],idx):
   if row[5:9] in colswap:items[j]=(*row[:5],*colswap[row[5:9]],*row[9:])
  box((0,.838,0),(.827,.106,.423),INK,.019)
  box((0,.838,.22),(.157,.088,.022),'#ffc449')
  box((-.188,1.243,.199),(.244,.081,.021),SIL,.005)
  for s in (-1,1):box((s*.367,1.52,0),(.251,.067,.34),'#ffca2c',.015)
  with group((0,1.849,.038),(5+3*p,-10,-5)):
   cyl((0,.331,0),.472,.232,INK)
   cyl((0,.436,0),.518,.155,'#244775')
   box((0,.261,.353),(.892,.064,.561),INK,.032,(7,0,0))
   _star(0,.387,.518,.102,'#ffd541!')
  shoulder=point((-.455,1.398,0))
 tip=(-.296+.467*(1-q),2.471-.246*p,.111)
 mid=(.082+.38*(1-q),2.279-.262*p,.081)
 def bar(a,b,r,c):
  x,y,z=np.subtract(b,a)
  box(tuple((np.array(a)+b)/2),(r,dist(a,b)+.133,r),c,.047,(degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
 bar(shoulder,mid,.363,'#264777');bar(mid,tip,.30,'#264777')
 box(tip,(.39,.182,.382),'#ffb780',.056,(0,0,-12))
def outdoor(st,k,u):
 t=st.t;q=easeout(u,.025,.78);A=sin(t*8)
 if k=='windows':
  for j in [-1,0,1]:
   with group((j*5.41,0,0)):facade(j,5,21*q)
  st.camera((1.215,7.127-.344*q,.573),14-8.42*q,52-24*u,-12+7*u,-6+8*q,4)
  return
 items.extend(street_cache(k=='canopy'))
 if k=='hook':
  sign(.219,2.841,-.49,1.012,-8)
  a=ease(u,.081,.646)
  st.cast('boy',(-.126,0,0),-6+11*a,m='shock' if a>.39 else 'sad',head=(7-37*a,-13+18*a,-5+13*a),arms=(7+a*8,6+a*13),wave=(9,11+14*a),look=(.25,.84))
  st.camera((.026,2.23-.071*q,-.067),3.49-.414*q-.122*u,11-14*u,2+13*q,-7+10*q,6,focus=3.48-.94*q)
 elif k=='down':
  p=ease(u,.231,.522)
  sign(.244,2.841,-.694,.94,-8)
  st.cast('boy',(-.419,.012-p*.113,0),-2+14*p,m='scared' if p<.48 else 'sad',head=(-31+55*p+5*wob(u,.551),-4+15*p,6-15*p),arms=(10+p*35,12+p*16),wave=(18+31*p,21+26*p),look=(.75,.85-1.71*p))
  police(st,u)
  st.camera((.071,1.903-.221*p,0),4.15-.504*q,-8+17*u,5+2*p,-2+5*p+6*wob(u,.56),7)
 elif k=='canopy':
  for i,who in enumerate(['boy','mom','bully','director','dad','grandma']):
   z=1.94*u-1.721*i
   st.cast(who,(-5.42+.71*(i%2),0,z),-6+7*sin(i*7),m='sad',head=(21+5*sin(7*t+i),-5+11*cos(i),7*sin(i)),walk=sin(9*t+2*i))
  st.camera((-5.192,1.873-.211*q,1.94*u),7.37-2.09*q,8-5*u,5-9*q,5-9*q,5)
 elif k=='car':
  z=-5.4+8.1*u
  car(st,-1.258,z,'#fa4236',780*u)
  car(st,1.344,z-5*u-1,'#ffaa11',327*u)
  st.camera((-1.261,.94+.15*q,z+1.108),7.421-2.859*q,34-39*u,16-9*u,-6+10*q,6)

def school(t,ominous=0):
 _room('#ffe2aa','#db9d72','#f7a359',True)
 box((0,1.008,-2.899),(12,2.1,.19),'#2d8fa1')
 box((0,2.038,-2.792),(12,.164,.244),'#eeaf65')
 for x in range(-10,11):box((x*.55,1.003,-2.796),(.027,2,.014),'#246680')
 box((0,1.978,-2.761),(6.69,2.762,.167),'#824138',.035)
 box((0,1.976,-2.675),(6.472,2.558,.077),'#195760',.038)
 box((0,.657,-2.584),(6.74,.117,.346),'#ffbc73',.032)
 for x in [-2.7,-2.1,1.9,2.3]:box((x,.754,-2.506),(.308,.054,.072),W,.017)
 for j in range(-5,6):
  x=.62*j
  y=3.665+.034*j*j
  if j<5:rod((x,y,-2.63),(x+.62,3.665+.034*(j+1)**2,-2.63),.016,INK)
  if abs(j)>=1:
   col=['#f44d4f','#2b92b8','#ffac19','#249566'][j%4]
   box((x,y-.155,-2.537),(.50,.314,.03),col)
   _star(x,y-.16,-2.505,.094,'#fff688!',5,j*2.7)
 _clock(0,3.895,-2.623,.443,'#bc4a3e',W,9,10)
 for s in [-1,1]:
  _plant(s*3.93,0,-2.116,1.435)
  for z in range(-2,4):box((5.95*s,1.193,z),(.14,2.32,1.056),'#3793a2')
 if ominous:
  # Terrible warning in coloured chalk
  for i in range(-4,5):
   x=.305*i;h=[.563,.35,.487,.726,.512][i%5]
   box((x,1.564,-2.593),(.27,h,.032),'#1c3550')
   for s in (-1,1):
    for j in range(2 if h>.40 else 1):
     box((x+s*.051,1.548+h*.5-j*.148-.09,-2.567),(.051,.086,.055),'#fade67!')
  box((0,1.249,-2.534),(2.887,.331,.033),INK,.012)
  for s in [-1,1]:
   with group((s*.507,2.529,-2.553),(0,0,s*21)):
    ball((0,0,0),(1.003,.554,.044),INK)
    ball((0,.024,.021),(.836,.386,.034),RED)
    ball((0,.023,.052),(.132,.34,.026),INK)
    ball((-.112,.103,.071),(.093,.093,.027),'#fffacf!')
    box((0,.191,.074),(1.24,.15,.062),INK,.033)
   for j in range(3):
    with group((s*(1.023+j*.127),1.85+cos(j*3)*.06,-2.501),rot=(0,0,s*(6+j*4))):
     cone((0,0,0),.005,.086,.482,INK)
     ball((0,.255,0),(.173,.202,.037),INK)
def desk(x,z,col='#e9aa60'):
 with group((x,0,z)):
  box((0,.897,0),(1.746,.164,.994),col,.034)
  box((0,.811,0),(1.607,.129,.888),DK,.021)
  for s in (-1,1):
   box((s*.689,.428,0),(.082,.85,.793),'#318fa8',.027)
   box((s*.689,.08,0),(.122,.091,.863),INK,.021)
def page(top,frac=1):
 a=1 if top else -1
 box((0,a*.175,0),(1.,.352,.011),'#fffdf5!',.005)
 if top:
  for i in range(2):ball((-.244+i*.111,.132+i*.035,.015),(.185,.089+i*.051,.019),'#97daff!')
  _disc(.245,.174,.011,.094,SUN,.012)
  _disc(.245,.174,.018,.079,'#ffcc11!',.009)
  for j in range(min(10,round(frac*10))):
   with group((.245,.174,.022),(0,0,j*36)):
    box((0,.139,.002),(.017,.046,.017),SUN,.008)
 else:
  box((0,-.309,.009),(.984,.079,.014),'#67c143!',.005)
  for j in [-1,1]:
   box((.372*j,-.215,.018),(.021,.162,.015),'#914833')
   ball((.373*j,-.118,.023),(.137,.212,.025),'#2c9757!')
  box((0,-.19,.016),(.358,.223,.022),'#ffb637!',.007)
  for s in [-1,1]:
   box((.099*s,-.056,.027),(.279,.057,.024),'#e0433e!',.008,(0,0,-s*24))
   box((.111*s,-.183,.041),(.063,.072,.022),'#4ba5c8!')
  box((0,-.242,.048),(.072,.116,.02),'#a04038')
def crayon(col):
 cone((0,.033,0),.001,.031,.067,col)
 cyl((0,.226,0),.031,.319,col)
 cyl((0,.20,0),.032,.201,W)
 for y in (.098,.124,.251,.29):cyl((0,y,0),.034,.015,col)
def link(a,b,r,c):
 x,y,z=np.subtract(b,a)
 box(tuple((np.array(a)+b)/2),(r,dist(a,b)+r*.614,r),c,.021,(degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
def drawing(st,u):
 q=easeout(u,0,.92)
 t=st.t
 desk(0,.624)
 idx=len(items)
 st.cast('boy',(0,.009,-.071),0,.918,'smile',(5,2),head=(22+4*sin(11*t),15,-6),look=(.46,-1),wave=(57,65))
 del items[idx+57:idx+59]
 for j,v in enumerate(['#ff4162','#479ffc','#25c796']):
  with group((-.707+.067*j,1.012,.829-j*.087),(83,14+j*3,0)):crayon(v)
 with group((.022,.991,.64),(-90,-6,0),1.08):
  page(1,.5+.51*q);page(0)
  a=(4.5+5*q)*pi*.2
  with group((.245-.154*sin(a),.174+.154*cos(a),.034+.082*ease(u,.83,.97)),(23,0,-50)):
   crayon(SUN)
   hand=point((0,.249,0))
 elbow=(.512,1.254,.147)
 link((.425,1.205,-.074),elbow,.301,'#ffb309');link(elbow,np.array(elbow)*.38+np.array(hand)*.62,.241,'#ffb309')
 box(hand,(.257,.239,.253),'#ffbf8d',.014,(11,16,0))
 e=ease(u,.01,.625)
 st.camera((.024+.099*e,1.458-.402*e,.21+.482*e),3.642-1.566*e,-18+21*e,19+48*e,-9+16*e,6,focus=3.302-1.274*e)

def ripping(st,u,tear=False):
 lift=easeout(u,.01,.74) if not tear else 1
 b=ease(u,.296,.601) if tear else 0
 c=swing(u,.14,.53) if tear else 0
 t=st.t
 idx=len(items)
 st.cast('director',s=1.167,m='angry' if u>.36 or tear else 'shock',head=(7+10*lift-6*b,12-9*lift+5*b,4-12*lift+14*b),look=(.3*sin(t*9),-.811),arms=(0,0))
 del items[idx+18:idx+24]
 for j in [-1,1]:
  with group((.041-.041*lift,1.065+.254*lift,.577+.077*lift),(0,14-19*lift,-9+13*lift),1.16):
   with group((.127*b*j,.236*b*j,.044*j*b+.043*c*j),(j*7*c,15*c*j,j*7*b)):
    page(j==1)
    if b>.018:
     for n in range(25):
      box(((n-12)*.03997,.0,.001),(.028+.006*sin(n*3),.015+.025*(.5+.5*cos(n*4)),.009),'#fffdf5!',.002,(0,0,sin(n*100)*17))
    hand=point((j*.503,j*.135,.074))
  elbow=(j*(.72+.1*b),1.328+.288*b*j,.334)
  link((.591*j,1.548,.04),elbow,.37,'#243553')
  link(elbow,np.array(elbow)*.38+np.array(hand)*.62,.31,'#243553')
  link(np.array(elbow)*.41+np.array(hand)*.59,np.array(elbow)*.19+np.array(hand)*.81,.260,'#fff6ed')
  box(hand,(.251,.279,.271),'#ffbe96',.026,(13*b*j,-4*j,9-17*b*j))
 if not tear:st.camera((.114-.109*lift,1.651+.098*lift,.256),4.15-.817*lift,14-11*u,-7+8*lift,8-11*lift,6)
 else:st.camera((.032,1.515+.105*b,.577),2.913+.825*b+.149*c,-5+13*u,3+6*u,-5-4*c+12*b,8,focus=2.66+.77*b+.137*c)
def lesson(st,u):
 q=easeout(u,.091,.66)
 st.cast('director',(-.056-1.104*q,.017,-1.62),-12+37*q,1.067,'angry',(17,12+101*q),head=(4-9*q,-10+19*q,5+6*sin(6*u)),look=(.67*q,.4*q))
 x=(-.056-1.104*q)+(.56+.55*sin(radians(12+101*q)))*.967
 y=(1.35-.511*cos(radians(12+101*q)))*1.067
 z=-1.620-(.56+.55*sin(radians(12+101*q)))*sin(radians(-12+37*q))
 endpoint=(.185-.207*q,1.94+.373*q,-2.499)
 rod((x-.148,y-.035,z+.128),endpoint,.029,'#ffd678')
 ball(endpoint,.104,RED)
 st.camera((-.06+.055*q,1.729+.486*q,-1.991),6.792-2.67*q-1.48*ease(u,.44,1),-13+16*u,9-10*q,-6+11*q,5)
def heads(st,u):
 t=st.t
 for i,(k,x,z,s) in enumerate([('boy',0,0,.907),('bully',1.087,-1.729,.93),('mom',-1.087,-1.729,.901)]):
  a=ease(u,.018+i*.017,.364+i*.019);b=ease(u,.41+.044*i,.872+.033*i)
  gaze=(1,-1,1,-1)[i]
  desk(x,z+.69)
  st.cast(k,(x,0,z),-6*gaze,s,'scared' if b<.588 else 'sad',head=(-6+9*a+27*b,gaze*(4+38*a-26*b),6*cos(9*u+i)),look=(gaze*(.12+.79*a),.26-.94*b),wave=(45+17*a,43+21*b))
  box((x-.195,.989,z+.711),(.773,.021,.582),W,.009,(0,-11,0))
  with group((x+.406,1.019,z+.807),(88,-24,0)):crayon(RED)
 st.camera((.05,1.567+.02*u,.065),5.628-1.24*easeout(u,.05,.37)-2.081*ease(u,.43,1),11-19*u,7+14*u,5-9*u,4)
def rules(st,k,u):
 if k in ('hook','down','windows','car','canopy'):return outdoor(st,k,u)
 t=st.t
 if k=='heads':
  with group((0,0,-2.66)):school(t)
  heads(st,u)
 else:
  school(t,k=='explain')
  if k=='draw':drawing(st,u)
  elif k in ('teacher','tear'):ripping(st,u,k=='tear')
  elif k=='explain':lesson(st,u)
  else:raise KeyError(k)
