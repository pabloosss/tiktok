"""Niebo. Brama, wydział odwołań i winda."""
from stage import *
from bank import grandpa, rich
from opening import recol,ring
from rules import link
from sets3 import _star,_disc
import actors_r6 as ac

G='#ffa719';Y='#ffcf35';L='#fff195!';T='#ce6415';W='#fffbec';A='#a5d9ff';M='#69ccf8';D='#2453ab';N='#172b65';R='#ff2645';K='#241d37';SK='#ffbf8f';C='#4c88ea';F='#e7f6ff'
sides=(-1,1)
parakeys='verdict appeal fourteen demand clerk receiver gcall driver missing stamps down'.split()
def _halo(t,x=0,y=2.49,z=0):
 with group((x,y+.037*sin(t*4.2),z),(99+5*cos(3*t),0,3*sin(t*2.7))):
  ring(0,0,0,.353,.041,G)
  ring(0,0,-.015,.356,.032,'#ffe341!')
  ball((.35*cos(t*4),.35*sin(t*4),-.042),.075,L)
  ball((.35*cos(t*4),.35*sin(t*4),-.047),(.227,.017,.024),'#ffffef!')

def grand(st,pos=(0,0,0),rot=0,s=1,m='smile',head=(0,0,0),arms=(0,0),wave=(0,0),walk=0,voice=0,look=(0,0)):
 hs=grandpa(st,pos,rot,s,m,head,arms,wave,walk,voice,look)
 if isinstance(rot,(int,float)):rot=(0,rot,0)
 with group(pos,rot,s):_halo(st.t,y=2.43)
 return hs

def _cloud(x,y,z,s):
 with group((x,y,z),scale=s):
  ball((0,0,0),(3.8,.72,1.52),F)
  for j in range(5):
   a=1.3-.487*abs(j-2)+.18*cos(j*20+x)
   ball(((j-2)*.699,a*.25,.27*sin(j+x)),(1.48,a+.45,1.31),F)
def _spire(x,y,z,s):
 with group((x,y,z),scale=s):
  cyl((0,0,0),.676,4.35,F)
  for a in range(0,360,45):
   with group(rot=(0,a,0)):
    box((0,1.46,.658),(.228,1.003,.045),C,.024)
    _disc(0,1.95,.653,.119,C,.051)
    box((0,1.229,.688),(.261,.038,.03),Y)
  for h,col,w in [(0,G,.731),(.792,G,.79),(.93,W,.803),(2.09,G,.756),(2.25,Y,.739)]:
   cyl((0,h,0),w,.124,col)
  ball((0,2.24,0),(1.39,1.59,1.39),G)
  cone((0,3.027,0),.191,.037,.836,Y)
  ball((0,3.45,0),.168,L)
def _pillar(x,y,z,s):
 with group((x,y,z),scale=s):
  cyl((0,1.811,0),.263,3.602,W)
  for j in range(8):
   a=j*pi/4
   cyl((.26*cos(a),1.81,.26*sin(a)),.044,3.134,A)
  for y,w,c in [(.09,.48,G),(.244,.39,W),(.384,.356,Y),(3.32,.37,G),(3.48,.42,W),(3.618,.458,Y)]:
   cyl((0,y,0),w,.138,c)
  cone((0,3.881,0),.376,.057,.408,G)
  ball((0,4.111,0),.177,L)
def _gate(z,v):
 for sn in sides:
  _pillar(1.973*sn,0,z,1.206)
  with group((1.973*sn,0,z),(0,89*v*sn,0)):
   for y in [.252,.611,2.901]:
    box((-.976*sn,y,0),(1.963,.129,.117),G,.033)
    box((-.976*sn,y,.062),(1.963,.041,.029),Y)
   for i in range(7):
    h=2.968+.81*sin(i*pi/12)
    dx=-(.127+.299*i)*sn
    cyl((dx,.5*(h+.189),0),.067,h-.189,Y if i%2 else G)
    ball((dx,h,0),.153,G)
    cone((dx,h+.12,0),.109,.008,.229,Y)
    box((dx,.42,0),(.184,.184,.146),Y,.029,(0,0,45))
   _disc(-sn*1.683,1.871,.065,.247,T,.126)
   _disc(-sn*1.683,1.871,.155,.191,Y)
   _star(-sn*1.683,1.871,.188,.156,L)
 for i in range(19):
  a=(i-9)*pi/30
  box((2.394*sin(a),2.912+2.39*cos(a),z),(.344,.263,.319),W,.009,(0,0,-degrees(a)))
  box((2.322*sin(a),2.912+2.322*cos(a),z+.168),(.333,.082,.043),Y,.008,(0,0,-degrees(a)))
 _disc(0,5.25,z+.086,.487,G,.288)
 _disc(0,5.25,z+.24,.413,D,.067)
 _star(0,5.25,z+.317,.332,L,5)
@lru_cache(None)
def _background(gates):
 start=len(items)
 for sn in sides:
  for i in range(4):
   _spire(sn*(2.101+i*2.15),.747+sin(i*4.14+sn)*.925,-11.2+1.794*i,.844+.610*(i%2)+.23*sin(i*8-sn))
  for j in range(3):_pillar(sn*3.47,0,2.88-3.909*j,.893+.14*j)
  for j in range(4):
   _cloud(sn*(3.348+1.767*j),.353+.36*sin(j*91),-4.667+1.358*j,1.137+.569*j)
  _cloud(sn*3.211,-.186,2.57,.79)
  _cloud(sn*2.73,-.193,5.127,.762)
  _cloud(sn*5.2,3.755,-11.35,1.239)
  _cloud(sn*8.15,5.185,-16.972,1.417)
 _cloud(0,.01,-7.862,2.198)
 _cloud(1.132,5.431,-18.407,1.184)
 if gates:_gate(-5.4,.983)
 box((0,-.238,0),(8.2,.368,16.9),'#5a91cc',.061)
 for i in range(-5,9):
  box((0,-.064,i),(7.16,.128,.988),F,.014)
  for sn in sides:
   box((sn*1.133,.008,i),(.116,.018,.986),G)
   box((sn*1.278,.009,i),(.048,.019,.986),Y)
   box((sn*1.183,.017,i),(.227,.03,.227),Y,.021,(0,45,0))
 out=tuple(items[start:]);del items[start:];return out
def heaven(st,gates=True):
 items.extend(_background(gates))
 t=st.t
 for i in range(34):
  x=sin(7.23*i)*3.664;y=(t*.324+.875*i)%4.697;z=-4.61+3.983*(.5+.5*cos(i*24.71))
  a=.037+.043*sin(i*9+t*3.112)
  if a>.013:
   ball((x,y,z),(.028,a*2,.028),L)
   ball((x,y,z),(a*1.431,.023,.025),L)
def _wings(t):
 for s in sides:
  with group((.241*s,1.228,-.246),(0,s*(6+16*sin(t*4)),s*(7+8*cos(t*4)))):
   ball((.441*s,.151,-.061),(.911,.715,.178),A,(0,0,s*21))
   for j in range(6):
    x=.734+.122*cos(.644*j);y=.707-.184*j
    a=1.297-.095*j;rot=(0,0,s*(44-8*j))
    ball((s*x,y,-.15+.04*j),(a,.266,.155),A,rot)
    ball((s*x,y+.046,-.093+.04*j),(a,.274,.123),W,rot)
   for j in range(4):
    ball((s*(.372+.021*j),.312-.124*j,.128+j*.009),(.647,.184,.124),F,(0,0,s*(21-7*j)))
   ball((.415*s,.174,.18),(.119,.236,.065),L)
   ball((.415*s,.174,.18),(.219,.086,.078),L)
def signet(t=0):
 # The centre of the red stone is the local origin. Normal faces +Z.
 _disc(0,0,-.058,.136,T,.056)
 _disc(0,0,-.034,.129,G,.047)
 _disc(0,0,-.013,.111,Y,.029)
 _disc(0,0,-.005,.098,'#88123c',.015)
 for j in range(8):
  b=pi*j/4
  ball((.113*cos(b),.113*sin(b),-.011),.033,L)
 box((0,0,.009),(.134,.134,.061),'#e90926',.015,(0,0,45))
 box((-.009,.014,.028),(.105,.105,.032),'#ff2433!',.015,(0,0,45))
 ball((-.024,.046,.048),(.047,.021,.015),'#fff4bf!',(0,0,41))
 a=max(0,cos(6*t))**7
 if a>.004:
  ball((-.041,.049,.054),(.016,.14*a,.013),L)
  ball((-.041,.049,.054),(.183*a,.014,.012),L)

def angel(st,pos=(0,0,0),rot=0,s=1,m='smile',head=(0,0,0),arms=(0,0),wave=(0,0),voice=0,look=(0,0)):
 hs=_angel(st,pos,rot,s,m,head,arms,wave,voice,look)
 with group(hs[0],(0,rot,0),s):
  box((0,.002,-.045),(.191,.153,.379),G,.017)
  with group((0,0,.163)):signet(st.t)
 return hs

def _angel(st,pos=(0,0,0),rot=0,s=1,m='smile',head=(0,0,0),arms=(0,0),wave=(0,0),voice=0,look=(0,0)):
 t=st.t+pos[0]*2
 with group(pos,(0,rot,0),s):
  _wings(t)
  begin=len(items)
  hs=ac.person('director',t,m,voice,blink(t),look,head,arms,wave)
  end=next(i for i in range(begin,len(items)) if items[i][1:4]==(1.055,1.005,.9))
  del items[end:]
  recol(begin,{'#243553':W,'#c42e4c':D,'#263650':C,'#492b31':Y})
  box((.219,1.182,.203),(.214,.142,.043),D,.009)
  _star(.211,1.191,.227,.072,Y)
  with group((0,1.862+.009*sin(3*t),.021),head,(.669,.658,.724)):
   begin=len(items)
   ac._face('bully',m,voice,blink(t),look)
   recol(begin,{'#411e1c':'#b46325','#91462b':'#ffc144'})
   for sn in sides:
    box((sn*.233,-.026,.523),(.402,.034,.022),N,.006)
    box((sn*.44,-.021,.285),(.028,.036,.499),N,.006)
    box((sn*.233,-.186,.524),(.386,.03,.022),N,.006)
    for k in sides:box((sn*.233+.187*k,-.106,.524),(.03,.182,.026),N,.006)
   box((0,-.08,.524),(.122,.032,.024),N)
  _halo(t,y=2.529)
  return [point(p) for p in hs]
def _file(x,y,z,rot=(0,0,0),th=.023,stamp=0,clip=False):
 with group((x,y,z),rot):
  if clip:
   box((0,-th-.014,0),(.697,.088,.826),N,.025)
   box((0,.026,-.355),(.326,.076,.119),Y,.014)
  box((0,-th*.5,0),(.622,th,.733),F,.004)
  box((-.121,.003,-.233),(.257,.008,.061),C)
  for j in range(4):box((-.034,.003,-.117+j*.076),(.432,.009,.031),'#638bb8')
  if stamp:
   with group((.083,.014,.101),(-90,0,-9)):
    c=R if stamp<0 else '#02bc71'
    _disc(0,0,0,.164,c,.019)
    if stamp<0:
     for a in (-45,45):box((0,0,.018),(.235,.043,.01),W,.004,(0,0,a))
    else:
     box((-.057,-.027,.023),(.13,.041,.014),W,.005,(0,0,-47))
     box((.037,.005,.023),(.201,.043,.014),W,.005,(0,0,51))
def _desk():
 box((0,.52,.414),(2.386,1.047,.778),D,.031)
 box((0,.567,.813),(2.17,.73,.081),M,.033)
 for j in range(7):box((.286*(j-3),.578,.854),(.109,.721,.052),A,.014)
 box((0,.943,.439),(2.68,.125,1.054),G,.023)
 box((0,1.04,.438),(2.705,.127,1.069),W,.022)
 box((0,.117,.407),(2.478,.206,.844),Y,.015)
 _disc(0,.541,.889,.333,G,.089)
 _disc(0,.541,.94,.277,D,.064)
 _star(0,.541,1.004,.206,L)
 for x in [-1.093,1.093]:
  cone((x,1.284,.227),.082,.107,.342,C)
  for i in range(3):
   with group((x+.05*(i-1),1.453,.213),(0,7,(1-i)*15)):
    cyl((0,0,0),.024,.304,(R,N,G)[i])
    cone((0,.18,0),.025,.003,.055,W)
def _phone(x,y,z,sn,t):
 with group((x,y,z),(9,sn*64,-sn*9+4*sin(5*t))):
  box((0,0,0),(.315,.611,.084),N,.037)
  box((0,0,.047),(.287,.575,.024),C,.025)
  _star(0,-.006,.077,.081,Y)
  for j in range(2):_disc(-.068+j*.063,.211,.075,.026,K,.017)
def _grandcall(st,m='sad',head=(0,0,0),wave=8,arms=4,sn=-1,take=1,look=(0,0),voice=0):
 t=st.t;start=len(items)
 grand(st,m=m,head=head,voice=voice,wave=(wave,0) if sn==1 else (0,wave),arms=(arms,0) if sn==1 else (0,arms),look=look)
 j=next(j for j in range(start,len(items)) if items[j][1:4]==(.337,.593,.35))
 j+=3*int(sn==1);del items[j:j+3]
 p=(sn*(.364+.132*take),1.211+.616*take+.012*sin(t*6),.744-.603*take)
 grip=(p[0]+sn*.083,p[1]-.153,p[2]+.051)
 elbow=(sn*(.439+.242*take),1.128,.301-.172*take)
 link((sn*.476,1.379,.031),elbow,.339,'#ae573a')
 link(elbow,np.array(elbow)*.3+np.array(grip)*.70,.242,'#ae573a')
 box(grip,(.217,.222,.224),SK,.016)
 _phone(*p,sn,t)
def _desk_scene(st,k,u):
 _desk()
 q=easeout(u,.08,.82);t=st.t
 if k=='appeal':
  thrust=ease(u,.131,.52)
  start=len(items)
  hs=grand(st,(-.812+.09*thrust,0,1.596-.112*thrust),132,1,'angry',(15-26*thrust,21,5),(21,4),(67+12*thrust,5),voice=st.lip)
  j=next(j for j in range(start,len(items)) if items[j][1:4]==(.337,.593,.35))
  del items[j:j+3]
  grip=(-.321+.41*thrust,1.269+.163*(1-thrust),1.134-.381*thrust)
  link((-.491,1.332,1.86),(-.311,1.216,1.362),.335,'#ae573a')
  link((-.311,1.216,1.362),grip,.259,'#ae573a')
  box(grip,(.281,.22,.186),SK,.024,(0,-11,0))
  angel(st,(.468,0,-.331),-22,1.,'shock' if thrust>.62 else 'smile',(17-21*thrust,-9,4),wave=(31+31*thrust,27))
  _file(-.258+.496*thrust,1.133+.182*(1-thrust),.926-.49*thrust,(4-4*thrust,-17,0),.02)
  for j in range(6):_file(.801,1.139+j*.031,.596,(0,9*sin(j),0),.03,-1)
  st.camera((-.193+.349*q,1.356,.607),4.157-.816*thrust,21+13*u,28+9*q,-4+8*thrust+5*wob(u,.52),7)
 elif k=='fourteen':
  angel(st,(.429,0,-.31),-9,1.,'sad' if u<.42 else 'angry',(5+17*q,-21+23*q,-6),arms=(7+53*q,21+48*q),wave=(45+24*q,43+43*q))
  for j in range(14):
   a=max(0,u-.16-.018*(13-j));b=ease(a,0,.321);f=ease(a,.185,.411)
   x=-.313-.001*j+.043*sin(j)+b*(.011*j+.029)
   z=.476+.015*cos(j*5)+b*(.411+.059*j)
   y=1.177+.077*j+.124*sin(b*pi)-f*(1.021+.075*j)
   if j<4:x=-.498-.012*j;z=.542;y=1.177+.077*j;b=0
   _file(x,y,z,(-66*b,13*sin(j+4*b),31*b),.072,-1)
  st.camera((-.113+.331*q,1.591+.118*q,.233),4.637-1.602*q,-11+16*q,14-6*q,6-9*q,7)
 elif k=='clerk':
  a=sin(t*3);b=sin(9*u)
  start=len(items)
  _angel(st,(0,0,-.222),0,1,'sad' if u<.51 else 'angry',(-9*b,4*a,-5+6*u),arms=(0,12),wave=(22,73+11*b),voice=st.lip,look=(a,2.4*b))
  _file(.394,1.493+.022*a,.467,(53,8,-11),.034,-1,True)
  j=next(j for j in range(start,len(items)) if items[j][1:4]==(.351,.591,.36))
  del items[j:j+3]
  link((-.486,1.375,-.2),(-.671,1.146,.02),.321,W)
  link((-.665,1.153,.016),(-.597,1.583,.023),.268,W)
  box((-.604,1.701,.015),(.192,.198,.191),SK,.016)
  _phone(-.506,1.864,-.121,-1,t)
  box((-.603,1.7,.049),(.125,.151,.234),G,.012)
  with group((-.603,1.7,.199),(0,-9,0),1.015):signet(t)
  st.camera((-.04,1.633+.167*q,-.113),4.848-2.428*q,-7-12*u,7-7*q,3-7*u,9)
 elif k=='stamps':
  press=ease(u,.19,.392)-ease(u,.47,.707);p=.591*(1-press)
  z=len(items)
  grand(st,(0,0,-.276),0,1,'smug' if u>.43 else 'angry',(17,0,8),wave=(47,78-11*press))
  j=next(j for j in range(z,len(items)) if items[j][1:4]==(.337,.593,.35))
  del items[j+3:j+6]
  _file(0,1.127,.613,(0,0,0),.02,1 if u>.38 else 0)
  dx=.442*(1-ease(u,0,.242))+.367*ease(u,.471,.722)
  with group((.083+dx,1.157+p,.714)):
   cyl((0,.038,0),.194,.076,N)
   cyl((0,.096,0),.181,.052,'#0ccb84')
   cyl((0,.184,0),.078,.151,Y)
   ball((0,.271,0),(.332,.203,.32),'#038455')
   box((.079,.311,0),(.272,.221,.291),SK,.028)
   link((.118,.297,0),(.527-dx,.086-p,-.598),.262,'#ae573a')
   link((.527-dx,.086-p,-.598),(.431-dx,.227-p,-1.001),.291,'#ae573a')
  st.camera((.043,1.212+.174*(1-q),.641),3.34-1.884*q,14-37*q,11+48*q,9-17*q+6*wob(u,.392),7,focus=3.271-1.89*q)
def _lift(st,u):
 q=ease(u,.03,.379);v=ease(u,.519,.929)
 y=3.885*v
 st.camera((0,1.702-.454*q,-.026),6.143-2.793*q,-6+11*u,7-12*u,3-8*u,9)
 with group((0,y,0)):
  for sn in sides:
   _pillar(1.306*sn,0,0,.878)
   box((sn*1.814,1.663,-.174),(1.344,3.319,.414),F,.055)
   x=sn*(.59+1.191*q)
   box((x,1.575,.113),(1.208,3.3,.141),G,.023)
   box((x,1.575,.204),(1.098,3.085,.042),Y,.018)
   for a in range(4):box((x-.407+a*.266,1.611,.231),(.083,2.973,.042),G,.021)
   box((x-.489*sn,1.579,.244),(.097,.509,.097),N,.025)
  _disc(0,3.503,.127,.493,N,.113)
  _disc(0,3.505,.201,.435,G,.071)
  for sn in sides:box((sn*.122,3.488,.267),(.391,.123,.064),R,.019,(0,0,42*sn))
  for j in range(9):_cloud((j-4)*1.007,-.253,1.025,.564)
 grand(st,(0,0,-.36),0,1,'angry' if u<.57 else 'shock',(-15+18*q+34*v,6*sin(u*8),4),arms=(5+25*v,3+31*v),wave=(7+21*v,4+22*v))
 box((0,1.693,-1.521),(3.119,3.417,.122),D if v<.272 else '#7c1913')
 for sn in sides:
  box((sn*1.15,1.692,-.724),(.126,3.436,1.509),N)
  for j in range(4):box((sn*(.523+.172*j),1.696,-1.435),(.064,3.467,.056),L if v<.141 else '#ff4007!')
  box((sn*1.004,1.427,-.677),(.064,3.683,.079),L if v<.141 else '#ff7715!')
 if v>.07:
  for i in range(38):
   a=sin(i*15)*2.281;h=((v-.07)*6.7+.51*i)%5.7
   box((a,h-1.87,.22+.48*sin(6*i)),(.024,.185,.034),'#ff7014!',.008,(0,0,6*sin(i)))
  start=len(items)
  for i,o in enumerate(items):
   if o[8]:continue
   r,g,b=o[5:8]
   items[i]=(*o[:5],min(255,r+61*v),g*(1-.41*v),b*(1-.616*v),*o[8:])
def paradise(st,k,u):
 t=st.t;q=easeout(u,.002,.806); b=sin(t*4.68)
 heaven(st,k!='verdict')
 if k in ('appeal','fourteen','stamps','clerk'):_desk_scene(st,k,u)
 elif k=='verdict':
  v=ease(u,0,.43)
  _gate(4.683,v)
  grand(st,(0,.012,.498*u),0,1.,'shock' if .239<u<.696 else 'smile',(-16+9*q,-23+38*q,-7+12*u),arms=(11+13*q,7+8*q),walk=sin(9*u),wave=(2+29*q,3+24*q))
  for s in sides:
   _angel(st,(s*1.658,.341+.14*sin(t*4+s),-.291),s*-29,.843,'smile',(9,-8*s,4*s),arms=(37,38),wave=(22,24))
  z=8.361*(1-u)**2+3.073+.45*u
  st.camera((0,1.168+1.778*(1-u)**3+.329*u,0),z,1+6*u*u,10-16*u,7-13*q,5)
 elif k=='demand':
  f=ease(u,.197,.47);w=wob(u,.47)
  hs=grand(st,(0,0,0),7,1.,'angry',(5+12*f-8*w,-12+21*q,-7+13*f),arms=(21,19+17*b),wave=(67-41*q,87-54*f+12*w),voice=st.lip,look=(.76,-1.46*f))
  p=(.565+.52*sin(radians(21+17*b))*cos(radians(87-54*f+12*w)),1.349+.01*b-.514*cos(radians(21+17*b))*cos(radians(87-54*f+12*w)),.514*sin(radians(87-54*f+12*w)))
  box((hs[1][0]-.06,hs[1][1]-.162,hs[1][2]+.035),(.154,.271,.159),SK,.036)
  st.camera((.073+.218*f,1.654-.118*f-.061*w,.099),3.447-1.271*q+.361*f,3+23*u,1+12*f,4-9*f+5*w,9)
 elif k=='receiver':
  lift=ease(u,.159,.696)
  _grandcall(st,'shock' if lift<.46 else 'sad',(24-27*lift,-19+24*lift,-7*lift),take=lift,look=(-.45,-1.6+1.75*lift))
  st.camera((-.126,1.478+.295*lift,.187),3.242-.901*q,-23+24*q,16-11*lift,6-10*q,7)
 elif k=='gcall':
  _grandcall(st,'sad',(5*b,9*sin(t*3.1),5-12*u),wave=24+16*b,arms=4+16*q,voice=st.lip,look=(.73*b,-.54))
  st.camera((.03,1.757+.037*q,.013),2.717-.751*q,9-27*u,-8+11*u,4-7*q,7)
 elif k=='driver':
  with group((-1.489,0,1.526),(0,82,0)):
   _grandcall(st,'angry',(0,-44,0),wave=92+4*b,arms=2,voice=st.lip)
  with group((.459,0,-.237),(0,-19,0)):
   box((0,.681,-.03),(2.119,.174,.814),Y,.045)
   for sn in sides:
    box((sn*.901,.352,-.034),(.114,.711,.584),G,.033)
    box((sn*.912,1.046,-.331),(.083,1.12,.061),T)
   for j in range(3):box((0,.955+j*.231,-.336),(2.059,.208,.094),G,.023)
   z=len(items)
   rich(st,(0,.029,.018),0,1,'smug',(0,-3-18*q,4),wave=(18,71+18*b),arms=(2,25+14*b))
   del items[z:z+10]
   for sn in sides:
    box((sn*.194,.938,.181),(.378,.36,.723),N,.023)
    box((sn*.194,.671,.519),(.378,.651,.356),N,.025)
    box((sn*.194,.392,.523),(.375,.203,.43),K,.025)
   _halo(t,y=2.536)
  st.camera((-.698+1.091*q,1.581+.12*q,.78-.968*q),6.543-3.758*q,-11+15*u,17-15*q,3-7*q,8)
 elif k=='missing':
  _grandcall(st,'sad',(6+16*q,31*cos(6*u),-8+8*u),wave=64-59*q,arms=44-38*q,voice=st.lip,look=(sin(t*5),-1))
  st.camera((.126,1.673-.32*q,.062),2.381+2.691*u,-21+49*u,11+19*q,-5+8*u,9)
 elif k=='down':_lift(st,u)
