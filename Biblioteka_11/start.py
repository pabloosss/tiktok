"""Osiedle i wyprawa za miasto."""
from stage import *
from sets3 import _room,_rug,_plant,_disc
from opening import recol,ring,phone
from earth import _sedan
import math
openingkeys='city pay avoid sticker door knocks granny bath bill rise coat taxidrive inside wheel peel'.split()
D='#182033';G='#5e716b';M='#87a1ac';L='#ffcb6e!';W='#eee5cd';sides=(-1,1)

def fir(x,z,h):
 with group((x,0,z),scale=h):
  cone((0,.386,0),.035,.015,.778,'#413843')
  for j in range(4):
   cone((0,.352+.147*j,0),.26-.043*j,.016,.41,['#142c36','#183a40','#20424b','#334f54'][j])

def block(n):
 box((0,8,-2.14),(9,16,4.27),'#83949f')
 for i in range(-2,3):
  box((i*1.777,7.99,0),(1.736,15.92,.133),'#748491' if i%2 else '#abb2ad')
 for j in range(5):
  for i in range(-2,3):
   x=i*1.777;y=1.5+3*j
   lit=(n*31+i*75+j*53)%11 in (3,5,7,10)
   box((x,y,.126),(1.36,1.768,.13),W,.013)
   box((x,y,.205),(1.21,1.6,.068),['#ffd994!','#e19b52!'][j%2] if lit else '#20334c')
   box((x-.149,y,.243),(.06,1.65,.045),W)
   box((x,y+.41,.242),(1.211,.064,.043),W)
   box((x,y-.88,.257),(1.461,.105,.319),M)
   if i in (-2,1) and j:
    box((x,y-1.42,.414),(1.805,.13,.875),'#546170')
    box((x,y-.968,.792),(1.791,.939,.089),'#845448' if n%2 else '#596f79')
    box((x,y-.405,.798),(1.821,.096,.088),D)

@lru_cache(2)
def estate(night):
 idx=len(items)
 box((0,10,-43),(128,60,.55),'#1c2a48!' if night else '#778aa5!')
 box((0,-.179,0),(80,.29,70),'#253445')
 box((0,-.114,0),(3.1,.22,31),'#536172')
 for j in range(-13,10):
  for s in sides:
   box((1.57*s,-.013,j),(.132,.157,.969),'#798897')
  if j%3==0:ball((sin(j*3),-.01,j),(1.45,.039,.63),'#263e56')
 for i in range(26):
  fir((i-12)*1.24,-17+3.46*cos(9*i),5+2.28*sin(i*7)+3.41*cos(i*4)**2)
 for s in sides:
  for j in (-1,0,1):
   with group((5.907*s,0,8.981*j),(0,-90*s,0)):block(j+s)
  for j in (-11,-6,-2,4,8):
   x=s*2.114
   cyl((x,2,j),.059,4,D)
   cyl((x,.412,j),.128,.843,D)
   rod((x,3.8,j),(x-s*.6,4.1,j),.061,D)
   box((x-s*.535,4.067,j),(.593,.15,.37),D,.033)
   box((x-s*.535,3.986,j),(.547,.08,.32),L,.04)
   ball((x-s*.604,.011,j+.244),(.204,.013,.72),'#947553')
  fir(s*3.761,-3+s*.538,5.75)
  fir(s*4.147,-10,7.11)
 cache=tuple(items[idx:]);del items[idx:];return cache

def check(a=0):
 _disc(0,0,0,.25,'#effffc!',.021)
 _disc(0,0,.012,.225,'#029565!',.018)
 _disc(0,0,.024,.191,'#12bb78!',.009)
 for x,y,z,c in [(-.081,-.019,.134,-44),(.046,.012,.241,46)]:
  box((x,y,.041),(z,.054,.021),'#f8fff8!',.01,(0,0,c))
 if abs(a-.482)<.155:
  l=.204*swing(a,.327,.637)
  for t in (9,99):ball((.169,.151,.059),(l,.028,.015),'#ffffff!',(0,0,t))

def flat(sticker,shake=0,u=0):
 for s in sides:
  box((1.073*s,1.56,0),(.138,3.101,.275),'#342a34',.036)
  box((1.049*s,1.56,.135),(.048,3.101,.023),'#815648')
 box((0,3.123,0),(2.265,.137,.275),'#3a3541',.03)
 with group((0,0,shake)):
  box((0,1.517,0),(2.031,3.033,.133),'#573332',.029)
  for s in sides:
   for j,h in ((.644,.98),(2.011,1.717)):
    box((.461*s,j,.067),(.834,h,.055),'#a66547',.013)
    box((.461*s,j,.089),(.745,h-.095,.047),'#834239',.014)
    box((.461*s,j,.114),(.643,h-.218,.022),'#914f38',.011)
  for r,c,z in [(.084,'#d7b78a',.111),(.055,D,.14),(.032,'#537597',.162)]:
   _disc(0,1.905,z,r,c,.048)
  box((.786,1.252,.133),(.146,.396,.083),'#bc8c5c',.021)
  rod((.785,1.329,.156),(.785,1.329,.292),.043,'#e6c898')
  box((.648,1.329,.298),(.337,.086,.092),'#dab083',.029,(0,0,2-178*shake))
  _disc(.785,1.139,.185,.032,D,.025)
  box((0,2.482,.124),(.511,.468,.096),'#c4a26b',.046)
  box((0,2.482,.178),(.469,.424,.018),'#201d26',.012)
  for s in sides:_disc(s*.189,2.481,.19,.012,'#faeabc!',.012)
  if sticker:
   for j in (0,1):box((.067,2.412+j*.139,.196),(.045,.17,.015),W,.008,(0,0,-24))
   box((0,2.622,.196),(.246,.046,.017),W,.007)
   if u>=0:
    with group((.485,1.89,.129),(0,0,-7)):check(u)
  else:
   for j in sides:
    _disc(0,2.482+.069*j,.197,.088,'#ffe9b0!',.013)
    _disc(0,2.482+.069*j,.204,.044,'#201d26',.013)

def hallway(front=True,shake=0,u=0):
 box((0,2,-.21),(15,5.1,.261),'#d0bfa5')
 box((0,.878,-.07),(15,1.74,.07),'#376761')
 box((0,1.777,-.035),(15,.078,.072),'#8f774b')
 box((0,-.155,1),(15,.31,8),'#354358')
 box((0,3.686,1),(15,.113,8),'#636374')
 for j in range(-4,5):box((j,0,1),(.988,.016,7),'#747685')
 for s in sides:
  with group((s*3.94,0,0)):flat(not front)
  x=1.651*s
  box((x,2.56,.092),(.252,.578,.133),D,.028)
  box((x,2.564,.15),(.216,.483,.09),'#ffd194!',.024)
  box((x,1.406,.113),(.208,.279,.147),'#f0e2c3',.014)
  _disc(x,1.395,.201,.066,D,.024)
  _disc(x,1.395,.224,.042,L,.024)
 _plant(-1.518,0,.218,.921,'#754a3b')
 box((0,.023,.571),(1.618,.05,.741),'#573837',.019)
 flat(front,shake,u)

def home(st):
 _room('#b5a58b','#735249','#865f49',True)
 _rug(0,.35,5.,3.18,'#615760','#b06956','#836558')
 for i in range(-9,10):box((.536*i,2.41,-2.969),(.043,5,.042),'#ab9478')
 box((0,2.15,-2.824),(3.68,2.692,.215),'#573c37',.056)
 box((0,2.15,-2.644),(3.451,2.457,.216),'#24314d!',.029)
 _disc(-.691,2.907,-2.49,.231,'#fff2c7!',.02)
 for i in range(-5,6):
  h=.531+.433*sin(i*8.15)**2
  box((i*.292,.926+h/2,-2.498),(.28,h,.03),'#171c33!')
  for j in range(2):box((i*.292,1.132+.207*j,-2.459),(.089,.136,.011),L if i%3+j==1 else '#395576!')
 for s in sides:
  box((s*.486,2.161,-2.424),(.095,2.546,.122),'#916441')
  for i in range(4):box((s*(1.448+i*.146),1.953,-2.254+.077*sin(8*i)),(.192,3.46,.209),'#5f3840' if i%2 else '#95513b',.078)
  _plant(2.51*s,0,-1.69,1.37)
  box((s*1.43,.631,-.927),(.382,1.11,1.358),'#4a7775',.089)
 box((0,.814,-1.529),(3.07,1.487,.451),'#3d6261',.152)
 box((0,.406,-.938),(3.182,.677,1.359),'#498277',.103)
 st.night=.318

def car(st,u,k):
 z=0;t=st.t;w=sin(t*16)
 st.night=.54
 box((0,12,-32),(93,61,.15),'#717e92!')
 box((0,-.181,0),(80,.279,110),'#303747')
 for j in range(-9,4):
  zs=(j*3.6+u*12)%46-30
  box((0,-.028,zs),(.147,.044,1.755),W)
  for sn in sides:
   if not j:box((3.47*sn,-.027,0),(.119,.031,91),M)
   for i in range(2):fir(sn*(4.84+3*i+.71*cos(j*61)),zs+.9*i,6.918+3.67*sin(j*77)**2)
   if j%3==0:
    box((3.767*sn,.393,zs),(.136,.927,.156),W)
    box((3.767*sn,.707,zs),(.145,.147,.162),'#ee713a!')
 _sedan(st,0,0,u,False)
 with group((0,-.097+.014*sin(25*u),z),(.61*sin(u*15),0,1.13*sin(12*u)),.92):
  for person,s in (('boy',-1),('dad',1)):
   j=len(items);turn=ease(u,.09,.69)
   boy=s<0
   st.cast(person,(s*.644,.245 if boy else -.071,-.072),0,.88 if boy else 1.07,
    'sad' if boy else 'angry',head=(3*w,31*turn if boy and k=='inside' else -24*swing(u,.176,.694) if not boy and k=='wheel' else 0,3*w-5*s),arms=(0,0),wave=(9,9) if boy else (80+4*w,80-4*w),voice=st.lip if (boy and k=='inside' or not boy and k=='wheel') else 0)
   del items[j:j+10]
   rod((s*.994,1.574,.178),(s*.261,.945,.18),.063,D)
  ring(.627,1.257,.538,.377,.043,D)
  for i in range(3):rod((.627,1.257,.538),(.627+.377*cos(i*pi*2/3+w*.19),1.257+.377*sin(i*pi*2/3+w*.19),.538),.035,M)
  _disc(.627,1.257,.54,.093,D,.082)
 a=easeout(u,.08,.822)
 if k=='taxidrive':
  st.camera((0,1.274,.418+1.12*a),10.311-3.972*a,14-25*u,-3.9+6*a,6-11*a,7)
 elif k=='inside':
  st.camera((-.432-.095*a,1.525+.059*a,.086),2.772-.891*a,18-5*u,1,-2+4*u,7)
 else:
  st.camera((.497,1.525+.085*a,.098),2.361-.432*a+.134*wob(u,.56),-9+11*u,8-2*a,3-7*a,7)
def opening11(st,k,u):
 q=easeout(u,.026,.833);b=ease(u,.127,.887);t=st.t;w=sin(t*12)
 if k in ('city','avoid'):
  dark=k=='avoid'
  items.extend(estate(dark))
  if dark:
   from lesny import beast
   st.night=.961
   beast(st,(-.196,.044*sin(t*4),-3.614+2.67*u),8,1.379,'angry',(15-7*b,-26+31*b,-7+14*u),u=u)
   st.camera((-.136,3.389+1.027*b,-3.39+2.67*u),11.61-6.675*q,-13+13*u,-11+7*b,-6+9*u,8)
  else:
   st.night=.299
   z=-2.769+3.718*u
   with group((-5.226,0,-10.51),(0,14,0)):block(1)
   st.cast('boy',(0,.065*abs(w),z),(7,0,0),.88,'sad',head=(-6,-21+30*q,-8+11*q),wave=(-18*w,17*w),walk=w,voice=st.lip)
   for i in range(2):st.cast(['grandma','mom'][i],(1.014-2*i,.009,-6.049-i+.583*u),-14+38*i,.931,'sad',walk=sin(7*t+i))
   st.camera((.024,1.552-.271*b,z+.166),2.183+2.749*b,9+14*u,2-6*u,-5+8*q,7)
 elif k=='pay':
  home(st)
  hs=st.cast('dad',(.055,0,.517),175,1.07,'sad',head=(36,-17,0),wave=(75+9*q,27))
  with group(hs[0],(-18,10,8-8*q),1.203):
   with group((0,.258,.116)):
    phone(False)
    box((0,.079,.053),(.253,.244,.011),'#19436b!',.004)
    box((0,.147,.075),(.124,.016,.009),'#cdfaff!',.003)
    for i in range(3):box((0,.047-.038*i,.075),(.2-.029*i,.015,.009),'#86bdd6!',.001)
    box((0,-.139,.058),(.214,.073,.018),'#00c579!',.006)
    if u>.54:
     with group((0,.038,.105),scale=.391*easeout(u,.535,.651)):check(u+.11)
    else:
     with group((.123,-.083,.097),scale=.1):ball((1-1.6*easeout(u,.112,.538),0,.49),(1.369,1.369,1.366),'#fac5a4')
  p=hs[0]
  st.camera((p[0]-.065,p[1]+.239,p[2]+.16),1.791-.591*q,28-13*q,25-14*q,-8+10*q,9,focus=1.773-.591*q)
 elif k=='sticker':
  hallway(True);st.night=.203
  st.cast('boy',(-.482,.014,.698),71,.88,'smile',head=(-22,1,7),wave=(5,77))
  st.cast('dad',(1.43,0,.556),-54,1.07,'smile',head=(18,-15,-5),wave=(68,0))
  st.camera((.379+.109*b,1.756+.116*b,.241),5.24-3.831*b,19-17*b,5+2*b,4-11*b,8,focus=5.072-3.748*b)
 elif k in ('door','knocks'):
  v=sum(wob(u,x) for x in (.123,.411,.695)) if k=='knocks' else 0
  hallway(False,.056*v,u)
  st.night=.422 if not v else .873+.13*v
  if k=='door':
   st.cast('grandma',(-1.673,.008,.775+1.463*u),56,.95,'sad',head=(-10,8,4),walk=sin(t*7))
   st.camera((-.461+.463*b,1.741+.639*b,.227),6.215-4.611*b,-18+21*b,-4,4-7*b,7,focus=6.199-4.637*b)
  else:
   st.night=.851+.085*v
   st.camera((.009+.051*v,1.882+.074*v,.257),4.63-.896*q-.429*v,-7+14*u,-3+3*v,-5+12*u+4*v,7)
 elif k=='granny':
  _room('#896855','#644342','#ac8965')
  st.night=.692
  for i in range(-10,11):box((i*.322,1.67,-2.962),(.067,4.212,.025),'#b68c63')
  _plant(-.588,.02,-2.426,1.43)
  a=ease(u,.067,.37)-ease(u,.602,.884)
  with group((1.237,0,.718),(0,-56+21*q,0)):flat(False)
  st.cast('grandma',(-.087+.632*a,0,.84),36,1,'sad' if u<.588 else 'shock',head=(-3-9*q,14*a-8,8+6*wob(u,.62)),wave=(83,66+21*a),arms=(7,5),look=(.822,.441))
  st.camera((.349+.452*a,1.766,.878),3.037-.943*a+.176*wob(u,.611),-9+10*u,-4+5*b,6-11*q,6)
 elif k=='peel':
  from rules import link
  st.night=.517
  hallway(True,0,-1)
  a=ease(u,.218,.717)
  b=ease(u,.31,.89)
  ang=112-97*b
  loc=(-.409+.143*a,.141-.128*b,.488+.225*b)
  j=len(items)
  st.cast('boy',loc,ang,.88,'sad',head=(-21+34*b,-31+54*b,4-12*b),wave=(9,41),arms=(7,4),look=(.754,-.497*b))
  m=next(ix for ix in range(j,len(items)) if items[ix][1:4]==(.351,.591,.36))
  del items[m+2:m+4]
  with group(loc,(0,ang,0),.88):shoulder=point((.41,1.347,0))
  sticker=(.485-.108*b,1.89-.636*b,.14+.888*a)
  with group(sticker,(-11*a+22*swing(u,.224,.717),-31*b+11*swing(u,.25,.71),-7+18*a)):
   check(.22)
   hand=point((.079,-.235,.065))
  elbow=tuple((np.array(hand)+np.array(shoulder))*.5+np.array((.021,-.11*b,.058)))
  link(shoulder,elbow,.281,'#ffb309')
  link(elbow,hand,.247,'#ffb309')
  box(hand,(.244,.191,.266),'#ffbd91',.022,(0,12,16-21*u))
  st.camera((.427-.342*b,1.823-.304*b,.277+.491*b),1.69+1.691*b,18-6*u,-5+10*b,7-12*b,8,focus=1.692+1.438*b)
 elif k=='bath':
  st.night=.612
  _room('#74948f','#52676b','#314359')
  for i in range(-5,6):
   for j in range(7):
    box((.526*i,.262+j*.526,-2.945),(.513,.512,.077),'#486963' if j==3 else '#9fbabd',.011)
  with group((0,0,-1.826)):
   box((0,.384,0),(3.139,.762,1.576),'#dee9e9',.195)
   box((0,.787,0),(2.914,.087,1.354),'#739caa',.034)
   for s in sides:
    box((0,.865,.742*s),(3.242,.229,.193),'#e7ebea',.078)
    box((1.518*s,.865,0),(.218,.229,1.462),'#e7ebea',.078)
   for j in range(18):
    d=.091+.123*sin(j*91)**2
    ball((1.235*cos(58.7*j),.852+.025*cos(t*4+j),.528*sin(j*21.1)),(d,d,d),'#ddebee')
   for j in range(4):ball((-1.154+.516*j,.89+.031*sin(9*t+j),.514),(.357,.296,.341),'#effdfd')
   j=len(items)
   st.cast('grandma',(-.295,-.088+.021*sin(t*34),0),8,.945,'shock',head=(-6+4*w,9+19*sin(6*u),-8+2*w),arms=(7,5),wave=(82,86))
   del items[j:j+10]
   cyl((1.294,1.222,-.42),.047,.648,M)
   rod((1.293,1.519,-.421),(.916,1.519,-.42),.043,M)
   cyl((.916,1.466,-.42),.052,.128,M)
   ball((.916,1.339-.409*((u*2)%1),-.42),(.032,.068,.033),'#77e4f8!')
   with group((.711,.965,.391),(0,-41+16*q,6*sin(t*6))):
    ball((0,0,0),(.303,.241,.414),'#ffbd12')
    ball((0,.163,.098),.246,'#ffcb13')
    box((0,.144,.239),(.139,.061,.118),'#fc7721',.018)
    for s in sides: ball((s*.062,.174,.201),.033,'#201018')
  st.camera((-.269+.293*q,1.443,-1.732),2.749+2.151*q,-12+26*u,24-13*q,5-9*q,7)
 elif k in ('bill','rise','coat'):
  home(st)
  if k=='coat':
   a=easeout(u,.271,.819)
   hs=st.cast('dad',(0,0,.614),14,1.07,'angry',head=(18-26*a,-15,3),wave=(41+64*a,13))
   with group(hs[0],(3,14,24*wob(u,.496))):
    ring(0,-.064,.217,.092,.019,'#dadce2')
    box((0,-.235,.227),(.152,.192,.076),'#131f33',.021)
    for i in (-1,1):box((0,-.231+i*.039,.271),(.093,.037,.019),'#b8bac5',.009)
    box((0,-.409,.227),(.046,.206,.03),'#dae1e0')
    for j in range(3):box((-.025,-.386-j*.049,.217),(.047,.031,.042),'#e1e8dd')
    with group((-.04,-.197,.191),(0,0,-29+6*w)):
     box((-.039,-.067,.01),(.102,.244,.056),'#ef7f16',.016)
   x,y,z=hs[0]
   st.camera((x+.036,y-.131,z+.172),2.283-.582*a,0+8*b,7,-4+12*b,10,focus=2.151-.571*a)
   return
  a=easeout(u,.02,.442) if k=='bill' else 1
  shock=ease(u,.162,.477) if k=='rise' else 0
  st.cast('dad',(0,0,.516),4,1.07,'angry' if shock>.31 else 'shock',head=(21-25*shock+6*wob(u,.28),-7,4-9*shock),wave=(52+24*a-20*shock,56+25*a-20*shock))
  with group((.049,1.033+.288*a-.33*shock,1.233),(-7,1,4-6*a+2*w)):
   box((0,0,0),(.971,.644,.036),'#f8edd4',.02)
   box((0,.233,.025),(.971,.122,.016),'#b73328')
   for j in range(4):box((-.167+.031*(j%2),.098-.077*j,.024),(.511+.062*(j%2),.04,.011),'#606878')
   _disc(.275,-.096,.037,.132,'#bc312f',.026)
   box((.275,-.067,.057),(.043,.112,.018),W)
   _disc(.275,-.165,.058,.022,W,.017)
  if k=='bill':st.camera((.006,1.461+.098*q,1.109),3.993-.912*q,-12+13*u,11-7*q,4-7*q,7)
  else:st.camera((-.018,1.894+.081*shock,.795),2.919-.906*shock-.167*wob(u,.21),5-14*b,-4+3*q,-4+9*shock,8)
 elif k in ('taxidrive','inside','wheel'):car(st,u,k)
 else:raise KeyError(k)
