"""Leśna chata i jej gospodarz."""
from stage import *
from sets3 import _disc
import random

woodkeys='clearing approach claws price reader howmuch andrew hens whole who deny idea'.split()
fur='#243c42';tuft='#344f51';mantle='#476764';dark='#14222a';ink='#10111d';bone='#ffe4b2';tip='#ffc476';nose='#10131b'
scarf='#c03a24';stripe='#eb9442';shadow='#761d21'
def _branch(p,q,a,b,c):
 x,y,z=(n-m for m,n in zip(p,q))
 cone(tuple((m+n)*.5 for m,n in zip(p,q)),a,b,hypot(x,y,z),c,(degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
def _antler(r):
 c='#b37a46';cb='#d29355';cl='#f6d59a'
 A=(.42*r,.36,-.09);B=(.569*r,.729,-.18);C=(.949*r,.879,-.229);D=(1.08*r,1.176,-.116)
 _branch(A,B,.141,.111,c);_branch(B,C,.118,.089,cb);_branch(C,D,.088,.022,cl)
 ball(B,.21,c);ball(C,.17,cb)
 _branch(B,(.536*r,1.074,-.068),.087,.01,cb)
 _branch((.764*r,.791,-.212),(.774*r,1.26,-.266),.079,.012,cl)
 _branch(C,(1.27*r,.994,-.312),.068,.011,cb)
 _branch((.448*r,.431,-.111),(.487*r,.526,-.124),.152,.142,'#66463a')
def _snarl(t,m,v):
 # Copper eyes with deep sockets and notched brow
 angry=m in ('angry','smug','glare');openeye=m=='shock';sad=m=='sad';happy=m in ('smile','smug')
 a=.19 if openeye else .08 if angry else .134
 lid=1 if m=='glare' else max(.058,1-blink(t))
 box((0,.012,0),(1.392,1.142,1.015),fur,.227)
 box((0,-.059,.353),(1.294,.829,.389),dark,.177)
 for j in range(5):
  x=(j-2)*.199
  _branch((x,.412,.227),(x-.234,.738-.134*abs(j-2),.185),.19,.005,tuft if j%2 else mantle)
 for r in [-1,1]:
  _antler(r)
  a2=(17+2.7*sin(t*4+r))*r
  box((.798*r,.23,-.047),(.466,.272,.256),tuft,.09,(0,-11*r,a2))
  box((.789*r,.21,.076),(.309,.145,.05),'#8f5340',.035,(0,-11*r,a2))
  for j in range(3):
   _branch((.565*r,.19-.172*j,.23),((.852-.036*j)*r,-.139-.212*j,.161),.157,.006,[mantle,tuft,fur][j])
  with group((r*.312,.119,.544),(0,7*r,(12*r if angry else (-7*r if sad else 0))),1):
   box((0,-.005,0),(.529,.417,.108),ink,.054)
   ball((0,-.013,.051),(.375,2*a*lid,.07),'#ff952e!')
   ball((0,-.012,.067),(.316,1.71*a*lid,.05),'#ffe861!')
   if lid>.26:
    x=-r*.026+.019*sin(t*1.93)
    ball((x,-.013,.091),(.049 if angry else .079,1.46*a*lid,.016),ink)
    ball((x-.031,.025*lid,.103),(.041,.045*lid,.01),'#fffce2!')
   pitch=r*(20 if angry else -21 if sad else (-16 if openeye else (14 if r<0 else -6)))
   box((0,(.185 if angry else .246 if openeye else .194)+.019*sin(6*t+r),.063),(.578,.128,.116),tuft,.052,(0,0,pitch))
   if r==1:
    for j in (-1,1):box((.162+.046*j,.225+.014*j,.122),(.023,.132,.026),'#b68b65',.009,(0,0,-13))
 g=min(1.,.139+.85*v) if v>.035 else .36 if openeye else .096
 # Split jaw and curved lip
 w=.721+(.14 if happy else -.098 if openeye else .016)
 box((0,-.278-.087*g,.512),(w+.208,.359+.138*g,.268),fur,.105)
 box((0,-.251-.078*g,.654),(w,.113+.201*g,.089),'#200f1c',.042)
 if g>.32:ball((0,-.283-.163*g,.704),(.38,.109*g,.027),'#ed7761')
 box((0,-.08,.601),(.557,.221,.245),'#4a6260',.082)
 for r in (-1,1):
  if happy:box((.393*r,-.23,.697),(.157,.071,.061),'#200f1c',.024,(0,0,r*31))
  for i in (0,1):
   cone((r*(.257-.106*i),-.236+.034*i,.711),.011,.064-.022*i,.197-i*.107,bone,(7,0,-r*9))
  cone((r*.297,-.28-.184*g,.707),.043,.005,.089,bone,(-1,0,r*5))
  for j in range(3):ball((r*(.152+.041*j),-.119+.043*(j%2),.721),.024,dark)
 box((0,-.031,.752),(.316,.157,.142),nose,.061)
 ball((-.058,.013,.819),(.087,.029,.018),'#95b4a9')
def _paper(t):
 for r in (-1,1):
  with group((0,0,0),(0,12*r,0)):
   box((.461*r,0,0),(.936,1.133,.029),'#c4b998',.011)
   box((.461*r,.013,.021),(.91,1.122,.027),'#f8eaca',.009)
   for y in (.511,.31,-.482):box((.46*r,y,.039),(.822,.018,.009),'#614639')
   if r==-1:
    for j,sz in enumerate([.19,.177,.252,.069]):
     box((r*(.136+.206*j),.41,.039),(sz if j!=2 else .183,.105,.011),'#742e1e')
    box((-.455,.048,.048),(.79,.52,.021),'#212c38')
    for j in range(6):
     for i in range(9):
      if (j,i) in [(0,2),(1,4),(2,0),(2,6),(3,2),(3,8),(4,4),(5,1),(5,6)]:continue
      x=-.795+i*.085;y=.26-j*.085
      box((x,y,.062),(.073,.073,.012),'#fff4d8' if i!=5 else '#ffbe50')
      if j==3 and 3<=i<=7:
       if i==4:_disc(x,y,.072,.022,'#754332',.011);_disc(x,y,.08,.012,'#f8eaca',.009)
       else:box((x,y,.077),(.016,.054,.009),'#73492e',.003,(0,0,i*13))
   else:
    for i in range(4):
     h=.352-i*.067
     box((.552-i*.112,.136,.04),(.081,h,.015),'#923d2c')
    for j in range(5):box((.735,.23-j*.07,.04),(.201,.025,.01),'#4a4041')
    box((.462,-.119,.04),(.816,.076,.01),'#2d3636')
   for j in range(5):
    for i in range(2):box(((.25+.414*i)*r,-.221-.049*j,.04),(.343-.069*cos(i*2+j*5)**2,.022,.008),'#5a5141')
def _hand(t,r,grip):
 box((0,.01,0),(.394,.405,.306),dark,.106)
 for j in (-1,0,1):
  l=.25+.058*(j==0)
  with group((j*.126,-.08,.063),(7*sin(t*6+j)-11,-3*r,10*j)):
   box((0,-l*.5,.022),(.116,l,.117),tuft if j else fur,.05)
   _branch((0,-l+.03,.031),(.009,-l-.17,.078),.063,.008,bone)
   ball((0,-.041,.079),(.102,.121,.053),fur)
 box((-.157*r,.078,.099),(.179,.246,.161),tuft,.057,(24,0,33*r))
def beast(st,pos=(0,0,0),rot=0,s=1,m='idle',head=(0,0,0),voice=0,pose='idle',u=0):
 t=st.t;breath=.027*sin(3.26*t);hs=[]
 if isinstance(rot,(int,float)):rot=(0,rot,0)
 with group(pos,rot,s):
  for r in (-1,1):
   with group((.36*r,0,0),(0,r*13,0)):
    box((0,.777,.006),(.476,1.321,.537),fur,.099)
    box((0,.187,.117),(.515,.329,.692),dark,.094)
    for j in (-1,0,1):_branch((.151*j,.193,.386),(.163*j,.077,.59-.039*abs(j)),.082,.011,'#c7b492')
  with group((0,breath,0)):
   box((0,1.654,0),(1.071,1.217,.759),dark,.178)
   box((0,2.127,0),(1.397,.986,1.021),fur,.196)
   box((0,1.861,.42),(.746,1.144,.247),tuft,.12)
   for r in (-1,1):
    for i in range(3):
     _branch((r*(.436-.071*i),2.093-.141*i,.453),(r*(.152-.039*i),1.81-.166*i,.47),.149,.003,mantle)
    for j in range(3):_branch((r*(.54+.117*j),2.266,.019),(r*(.8+.156*j),2.664-.273*j,-.043),.19,.019,tuft)
   with group((0,2.489,.098),(-2,0,-6)):
    for i,col in enumerate((shadow,scarf,stripe,scarf)):
     box((0,.086*i-.128,.013),(1.5+.035*sin(4*i),.145 if i!=2 else .067,1.299),col,.071 if i!=2 else .033)
    with group((-.419,-.501,.592),(0,-5,9+4*sin(3*t))):
     box((0,0,0),(.353,.817,.152),scarf,.044)
     for y in (-.194,-.289):box((0,y,.07),(.348,.044,.015),stripe)
     for j in (-2,-1,0,1,2):cyl((.067*j,-.422-.057*abs(j%2),0),.026,.163,shadow)
   with group((0,3.126+.019*sin(4*t),.25),(head[0]+1.6*sin(3*t),head[1]+1.07*cos(3*t),head[2]+2.7*sin(2*t))):_snarl(t,m,voice)
   paper=pose=='read'
   if paper:
    y=2.876-1.446*u;z=1.392+.26*u
    with group((0,y,z),(-8-47*u,0,0)):_paper(t)
   for r in (-1,1):
    a=sin(4*t+r);e=(r*1.018,1.602+.072*a,.02)
    h=(r*.977,.914+.056*a,.289);ang=(0,0,r*8)
    if paper:
     e=(r*1.231,2.13-.516*u,.376);h=(r*.873,y+.085,z-.054)
     ang=(-7,0,-r*54)
    elif pose=='protest':
     e=(r*1.319,1.809,.269);h=(r*(.826-.393*u),1.629+.582*u,.858)
     ang=(24,0,-r*122)
    elif pose in ('point','explain') and r==1:
     e=(1.126,1.768+.428*u,.428);h=((.88 if pose=='explain' else .48),1.443+u*.749,1.132+.193*u)
     ang=(19,0,-155 if pose=='explain' else -115)
    elif pose=='arms':
     e=(r*1.244,1.744+.66*u,.375);h=(r*1.329,1.849+1.031*u,.911)
     ang=(9,0,-r*147)
    a0=(r*.631,2.27,.022)
    _branch(a0,e,.29,.219,fur);ball(a0,.561,tuft);ball(e,.44,fur)
    _branch(e,h,.226,.166,tuft)
    with group(h,ang):
     _hand(t,r,paper);hs.append(point())
 return tuple(hs)
def hen(st,pos=(0,0,0),rot=0,s=1,u=0):
 t=st.t+2*pos[0];b=sin(4*t);a=sin(6*t)
 with group(pos,(0,rot,0),s):
  for r in (-1,1):
   with group((.087*r,0,.01)):
    rod((0,.041,0),(0,.239,0),.027,'#ec9030')
    for j in (-1,0,1):rod((0,.028,0),(.051*j,.028,.112),.02,'#ffa32a')
  with group((0,.017*b,0)):
   box((0,.313,0),(.441,.36,.509),'#f6d58a',.148)
   for r in (-1,1):box((r*.218,.349,-.063),(.16,.233,.356),'#e59a36',.072,(29+18*b,0,r*17))
   box((0,.436,-.254),(.23,.198,.208),'#f2b352',.042,(28,0,0))
   with group((0,.506-.132*u,.144+.098*u),(36*u+6*a,15*b,-8*a)):
    box((0,.017,0),(.392,.382,.364),'#fff3c9',.088)
    for i in (-1,0,1):
     box((.054*i,.222,-.023+.062*i),(.108,.118+.057*(1-abs(i)),.134),'#d53023',.041,(0,0,-16*i))
    for r in (-1,1):
     ball((.105*r,.041,.182),(.051,.073,.043),ink)
     ball((.105*r-.009,.056,.204),.016,'#fff8df!')
    box((0,-.025,.222),(.139,.086,.139),'#ffa518',.016)
    ball((0,-.134,.19),(.072,.114,.046),'#d42d25')
def _pine(x,z,s=1,c='#193836'):
 with group((x,-.06,z),scale=s):
  cone((0,2.38,0),.19,.084,4.76,'#392831')
  for j in range(3):cone((0,2.681+j*.93,0),1.147-.218*j,.091,2.72-j*.208,c)
def _cabin():
 with group((.565,0,-3.22),(0,-9,0)):
  box((0,1.591,-1.471),(5.844,3.126,2.84),'#483138')
  for j in range(13):
   x=cos(17*j)
   box((0,.121+j*.259,.021),(5.962+.09*x,.253,.251),['#773c2d','#64322b','#734030'][j%3],.066)
  for s in (-1,1):
   box((2.791*s,1.654,.159),(.211,3.322,.29),'#48282a',.023)
   with group((s*1.596,4.213,-1.451),(0,0,-s*31)):
    box((0,0,0),(3.955,.218,4.095),'#212131',.014)
    for j in range(8):box((0,.146,j*.513-1.812),(3.933,.079,.084),'#344053',.022)
    box((0,-.013,2.051),(4.014,.226,.255),'#5a3327',.038)
  for j in range(7):
   box((0,3.386+j*.237,-.079),(5.844-.825*j,.241,.205),'#503135',.022)
  box((0,3.33,.293),(6.446,.191,.28),'#3a2932',.032)
  box((1.932,4.438,-2.116),(.594,2.462,.664),'#553635')
  box((1.932,5.651,-2.116),(.737,.185,.747),'#3a2a31',.019)
  _disc(0,4.051,.109,.503,'#351f24')
  _disc(0,4.051,.141,.428,'#ffb341!')
  for i in [0,90]:box((0,4.051,.18),(.081,.9,.085),'#572422',0,(0,0,i))
  for x in (-1.906,1.906):
   box((x,1.837,.168),(1.392,1.498,.159),'#381d24',.07)
   for i in (-1,1):
    for j in (-1,1):box((x+i*.299,1.849+j*.323,.244),(.518,.586,.041),'#ffb140!' if j==1 else '#ff8823!')
   box((x,1.131,.272),(1.483,.136,.249),'#9c6443',.023)
  box((0,1.463,.131),(1.781,2.894,.238),'#2d1f24',.045)
  for j in range(6):box(((j-2.5)*.242,1.403,.271),(.235,2.577,.093),'#72402e',.019)
  for j in (-1,1):box((0,1.418+.779*j,.338),(1.545,.177,.081),'#4a2d29',.018)
  ball((.493,1.349,.353),.183,'#d59444')
  for i in range(3):box((0,.113-.035*i,.236+i*.235),(2.123+.127*i,.222-.07*i,.417),'#50332a',.039)
  for i in range(11):ball((-2.414,.153+.264*(i//3),.562+.088*cos(i)),(.372,.309,.438),'#b77645')
def _forest(st,cabin=True):
 t=st.t;st.night=.52
 box((0,-.147,0),(52,.28,44),'#334348')
 box((0,6,-18),(72,64,.125),'#4b6476!')
 for r in (-1,1):box((22*r,5,0),(.1,64,60),'#405d71!')
 _disc(-6.12,8.071,-16.2,1.662,'#e1f4ec!',.064)
 rng=random.Random(2221)
 for j in range(21):
  x=(j-10)*1.59;z=rng.uniform(-15,-9)
  _pine(x,z,rng.uniform(1.47,2.38),'#254750')
 for i in (-1,1):
  for j in range(7):_pine(i*(3.836+rng.random()*2.141),-5.018+j*1.704,rng.uniform(1.142,1.966),'#16343a' if j%2 else '#133a38')
  for j in range(4):ball((i*(2.834+rng.random()),.261,-2.16+j*1.893),(1.741,1.162+.283*cos(j),1.947),'#294a3c')
 if cabin:_cabin()
 for j in range(53):
  x=rng.uniform(-3.48,3.48);z=rng.uniform(-2.381,4.356)
  if j%5==1:
   ball((x,-.011,z),(.719,.051,.486),'#5c797d')
   ball((x-.178,.017,z),(.173,.01,.036),'#99b3ae')
  else:
   box((x,.019,z),(.066,.029,.136),['#825133','#a16427','#7c9164'][j%3],.012,(0,37*j,0))
 for j in range(16):
  x=sin(43*j)*3.42+.087*sin(t*4+j);z=-1.459+sin(54*j)
  y=1.986+1.863*cos(j*863)+.082*cos(t*3-3*j)
  ball((x,y,z),.033+.013*sin(j*9+t*6),'#ffd569!')
def _show_bill(pos):
 with group(pos,(21,-147,-13)):
  box((-.024,.156,.041),(.412,.51,.015),'#f4e7c7')
  for j in range(5):box((-.02,.13+.033*j,.056),(.272,.011,.005),'#484856')
  box((-.012,.311,.054),(.32,.048,.009),'#ae2b28')
def _bill(h):
 with group((h[0]-.05,h[1]+.101,h[2]+.095),(-8,12,-14),1.19):
  box((0,0,0),(.476,.556,.021),'#ffedcd',.011)
  for j in range(6):box((0,.112-.038*j,.011),(.336 if j!=2 else .241,.013,.008),'#5f4b4d')
  box((0,.196,.016),(.378,.059,.011),'#ae2b28')
  _disc(.092,-.167,.013,.059,'#862a33')
  _disc(.092,-.167,.018,.046,'#fbedbd')
  box((.092,-.166,.041),(.063,.021,.01),'#ae2d25',.006,(0,0,-13))
def _from_cabin(st,k,u,q):
 _pine(-1.73,-1.456,1.485)
 _pine(1.751,-1.647,1.597)
 _pine(.782,-1.61,1.188)
 _pine(-.432,-1.84,1.684)
 _pine(-2.861,-.916,1.835)
 _pine(2.917,-.95,1.785)
 for j in (-1,1):
  for i in range(7):
   x=j*(.688+i*.336)
   box((x,.474,-.867),(.24,.927+.162*sin(17*i),.134),'#704537',.012,(0,0,5*cos(i*27)))
  box((j*1.781,.343,-.754),(2.32,.194,.081),'#8f5e41',.013)
 p=k=='price';t=st.t;l=st.lip;b=swing(u,.182,.871);a=ease(u,.139,.584);c=swing(u,.089,.39)
 h=st.cast('dad',(-.643,0,0),13,1.07,'angry' if p else 'shock',voice=l if p else 0,
            head=(-16+5*b+3*sin(13*u),-14+12*q if p else 18,-7+10*a),
            arms=(8+17*b,7+34*c),wave=(94+25*b+5*sin(16*u) if p else 16,31+24*c),look=(.153,.821))
 _bill(h[0])
 st.cast('boy',(.578,.066*c if not p else 0,.366),-9,.88,'shock' if p else ('angry' if a>.45 else 'sad'),voice=0 if p else l,
         head=(-20+5*b+2*sin(22*u),-12+18*q if not p else -18,-5+12*a),
         arms=(5+42*b,6 if p else 18+66*c),wave=(23+45*a,21 if p else 42+46*a),look=(0,.893))
 if p:st.camera((-.617-.114*q,1.886+.054*q,.187),4.424-1.071*q-1.053*a,13-18*u,17-10*q,9-13*q,9)
 else:st.camera((.437+.134*q,1.554+.087*q,.44),3.373-.568*q-.336*a,-8+16*u,23-9*q,-6+11*q,8)
def woodland(st,k,u):
 _forest(st)
 t=st.t;q=easeout(u,.013,.93)
 if k in ('price','who'):_from_cabin(st,k,u,q)
 elif k=='clearing':
  _pine(-2.982,4.346,1.237)
  _pine(3.21,6.747,2)
  beast(st,(0,0,-.562),-9,.93,'idle',head=(7,5,-3),pose='read',u=0)
  st.camera((.496,2.971-.642*q,-2.123),14.45-4.248*q,-15+19*u,5-9*q,-7+8*q,7)
 elif k=='approach':
  a=ease(u,.367,.89);d=4.31-1.88*q
  reveal=ease(u,.14,.72)
  h=st.cast('dad',(-1.165,.028*abs(sin(u*14)),d),148,1.07,'angry',head=(-12,-11,3),walk=.882*sin(u*14)*(1-a),wave=(43+44*a,7),arms=(7,4))
  _show_bill(h[0])
  st.cast('boy',(1.161-.131*q,.034*abs(sin(14*u+.61)),d+.461),-146,.88,'shock',head=(-26,-5,9),walk=sin(14*u+.61)*(1-a))
  beast(st,(0,0,-.129),-4,1,'glare',head=(2-3*a,-2,2),pose='read',u=.293-.094*a)
  # Hold bright eyes in the dark until the woods are visible.
  if reveal<1:
   for j,item in enumerate(items):
    if item[5:8] not in [(255,149,46),(255,232,97),(255,252,226)]:
     c=tuple(3+(v-3)*(.059+.941*reveal) for v in item[5:8])
     items[j]=(*item[:5],*c,item[8],*item[9:])
  st.camera((-.052+.092*reveal,3.257-1.078*reveal,.711),2.27+4.831*reveal,-5+6*u,-4-2*q,-2+5*q,6)
 elif k in ('claws','reader'):
  a=ease(u,.19,.73) if k=='reader' else 0
  l=ease(u,.066,.542)
  beast(st,m='angry' if a<.81 else 'idle',head=(5-8*a,-7*a,7-10*q),pose='read',u=a)
  if k=='claws':
   st.camera((-.903+.371*q,2.783-.038*q,1.455),1.683+.548*q,-21+26*q,15-11*q,-9+12*q,8,focus=1.633+.557*q)
  else:st.camera((.017,3.221-.236*q,.717),2.846+2.251*q,7-12*q,-4-4*q,3-6*q,8)
 elif k=='howmuch':
  a=easeout(u,.039,.393);b=swing(u,.032,.563)
  beast(st,m='shock',head=(1-13*b+9*u+3*sin(16*u),-14+14*u,-3+12*b),pose='arms',u=a,voice=st.lip)
  st.camera((-.039,3.066+.133*b,.652),4.101-1.414*a+.371*u,-17+17*q,-4-5*a,-8*b+3*u,8)
 elif k=='andrew':
  a=easeout(u,.101,.813);b=swing(u,.17,.616)
  beast(st,m='sad' if u<.43 else 'idle',head=(10-7*b+3*sin(14*u),-17+27*u,-9+17*a),pose='explain',u=a,voice=st.lip)
  st.camera((.118,2.676+.101*q,.447),5.429-.892*q,-20+24*u,0-4*q,1+3*sin(5*u),7)
 elif k=='hens':
  for j in [-1,1]:
   # The hens have adopted a vegetable crate as a coop.
   box((j*.781,.153,-.121),(.076,.326,1.119),'#915036')
   for i in (-1,0,1):box((j*.717,.121,i*.451-.121),(.106,.32,.101),'#793d22')
  box((0,.141,-.606),(1.512,.294,.086),'#784831')
  box((0,.063,.361),(1.518,.158,.066),'#bd7149')
  for j in range(26):box((.638*cos(12*j),.063,.327*sin(67*j)-.104),(.039,.064,.338),'#e6ab3f',.004,(j,51*j,0))
  hen(st,(-.361,.038,-.092),21-19*u,.909,swing(u,.022,.347))
  hen(st,(.323,.027+.085*swing(u,.534,.773),-.068),-12+29*ease(u,.47,.731),1.046)
  st.camera((-.242+.404*q,.527,-.111),3.621-.924*q,13-25*q,15-8*q,7-11*q,9)
 elif k=='whole':
  a=ease(u,.132,.468);b=swing(u,.125,.681)
  beast(st,m='angry' if u<.581 else 'sad',head=(7+10*b-4*u,-9+13*q,-9+14*a+2*sin(17*u)),voice=st.lip,pose='point',u=a)
  st.camera((.112,2.981,.651),4.631-1.745*a+u*.36,-15+26*q,-4-6*a,-5+8*a,7)
 elif k=='deny':
  a=easeout(u,.024,.224);b=ease(u,.23,.541);c=ease(u,.671,.901)
  beast(st,m='shock' if u<.263 else 'sad' if u<.677 else 'idle',head=(-15*a+23*b+4*sin(19*u),-14*sin(u*14)*(1-b)+19*c,4+10*sin(7*u)),voice=st.lip,pose='protest',u=a-.74*b+.441*c)
  st.camera((0,2.786+.103*c,.477),5.477-1.582*a+.63*b-1.117*c,-8+18*u,-9+4*q,5-11*q+8*c,8)
 elif k=='idea':
  a=ease(u,.091,.698)
  beast(st,(.248,0,-.176),-18,1,'smug' if a>.527 else 'idle',head=(32-17*a,-3+15*a,11-16*a),pose='explain',u=.193+a*.383)
  st.cast('boy',(-.679,.016,1.281),66,.88,'smile' if a>.37 else 'shock',head=(-31,43-55*a,2),arms=(11,17+41*a),wave=(2,19+54*a),look=(.638,.861))
  st.camera((-.084,2.23+.323*q,.487),6.671-1.25*q,9+8*q,-2-7*q,1+4*q,5)
 else:raise KeyError(k)
