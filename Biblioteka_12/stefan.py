"""Pożeracz Światów, jego wymiar i trening. Wszystkie współrzędne lokalne Y w górę, +Z w stronę widza."""
from stage import *
from random import Random
from common import wood
SKIN='#33323d';LIGHT='#5b5155';GUM='#922835';BLACK='#171623';IVORY='#ffdfa8';HORN='#a9a198'
def _stem(a,b,r,s,c):
 x,y,z=b[0]-a[0],b[1]-a[1],b[2]-a[2]
 cone(((a[0]+b[0])*.5,(a[1]+b[1])*.5,(a[2]+b[2])*.5),r,s,hypot(x,y,z),c,(degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
def _tube(nodes,c):
 for a,b in zip(nodes,nodes[1:]):
  _stem(a,b,a[3],b[3],c)
  if b[3]>.01 and b!=nodes[-1]:ball(b[:3],float(2*b[3]),c)
def _limb(a,b,r,s,shade=SKIN):
 _stem(a,b,r,s,shade)
 ball(a,2.*r,shade);ball(b,2.*s,shade)
def _jaw(t,opening,miss=False,pet=False):
 # A long eyeless skull. The lips split along a vertical seam.
 w=.71+.57*opening;h=1.53+.38*opening
 ball((0,.48,-.42),(3.18,4.35,2.52),SKIN)
 ball((0,1.51,-.08),(3.011,2.33,2.614),HORN)
 for side in (-1,1):
  with group(scale=(side,1,1)):
   _tube([(1.11,1.15,-.15,.473),(1.72,1.83,-.63,.32),(1.97,2.55,-.91,.191),(1.86,3.01,-.988,.103),(1.6,3.41,-.92,.002)],BLACK)
   _tube([(1.32,1.54,-.27,.101),(1.7,1.98,-.61,.084),(1.93,2.56,-.88,.006)],LIGHT)
   for j in range(3):
    off=j*.26
    _tube([(1.2,1.055-off,.09,.211),(1.68,1.18-.48*j,-.45,.163),(2.28+.32*sin(2*j),1.81-.72*j,-1.47,.007)],SKIN if j else LIGHT)
   for j in range(3):
    x=.14+j*.271
    _tube([(x,2.63-.15*j,-.038,.057),(1.1*x,2.25-.103*j,.79+.015*j,.056),(1.4*x,1.63-.27*j,1.2-.098*j,.049),(1.511*x,1.32-.33*j,1.28-.138*j,.003)],'#837777')
   for j in range(3):
    _tube([(1.37-j*.11,-.06-.28*j,.47,.23),(1.658-.095*j,-.681-.309*j,.22,.129),(1.73-.081*j,-1.23-.51*j,-.27,.054),(1.69-.18*j+.081*sin(t*4+j),-1.837-.47*j,-.41,.006)],SKIN if j%2 else LIGHT)
 ball((0,-.16,.85),(w*2+.48,2*h+.51,1.16),LIGHT)
 ball((0,-.16,1.082),(w*2+.30,2*h+.33,1.07),'#741c29')
 ball((0,-.16,1.327),(w*2+.061,2*h,.956),'#190e19')
 ball((0,-.18,1.63),(w*1.42,1.63*h,.49),'#09070d!')
 for j in range(4):
  f=.9+.1*sin(t*4+j*.44)
  ball((0,-.06-.293*j,1.888),(.45*f-.056*j,.256-.023*j,.039),['#761427!','#b53028!','#ff682d!','#ffa24f!'][j])
 # Asymmetrical layers of inward-hooked teeth.
 for side in (-1,1):
  with group(scale=(side,1,1)):
   for j in range(13):
    a=pi*(j+.53)/13.
    x=w*sin(a);y=h*cos(a)-.16
    f=(.47+.086*sin(17*j+side)+.133*(j in (2,4,10,12)))*(.70+.30*opening)
    if miss and side==1 and j==2:f=.108
    dr=.154+.018*sin(j*91)
    b=(x+.022,y,1.654);q=(x-f*sin(a)*.507,y-f*.534*cos(a)-.055,1.89+.083*sin(j*5))
    p=(x-f*sin(a)*1.02,y-f*1.15*cos(a)-.123,1.998+.072*sin(j*7))
    ball((x,y,1.545),(.398,.52,.444),'#a3343e')
    _tube([(*b,dr),(*q,.58*dr),(*p,.004)],IVORY if j%4 else '#e4b47e')
    if 1<=j<=11:
     _stem((x*.849,y*.844,1.697),(x*.59+.075*sin(j*6),y*.697-.119,1.892),.097,.002,'#b96453')
   for j in (3,6,9):
    a=pi*(j+.32)/13
    x=w*sin(a)+.21;y=h*cos(a)-.16
    _tube([(x,y,1.374,.122),(x+.134,y-.52,1.33,.089),(x+.222+.082*sin(t*4+j*9),y-.952,1.156,.009)],HORN)
   for j in (3,6):
    x=w*.81+j*.017;y=h*cos(pi*(j+.27)/13)-.375
    l=(.5+.54*sin(t*4+side+j))**2
    rod((x,y,1.91),(x+.062*sin(t*5+j),y-l,1.91),.018,'#d7e3ed')
    ball((x+.062*sin(t*5+j),y-l,1.91),(.059,.122,.058),'#9dbec5')
 if pet:
  _tube([(0,-.94,1.845,.27),(.02,-1.4,2.174,.28),(.12,-1.73,2.28,.22),(.19,-1.85+.063*sin(t*7),2.31,.187)],'#d05159')
def _claw(t,d=0):
 ball((0,0,0),(1.039,1.246,.618),SKIN,(-12,0,0))
 for j in range(-1,3):
  f=j-.5
  l=1.64-.32*abs(f)
  a=.218*f;b=.326*f;c=.401*f
  z=.18*sin(t*3.3+j)+d
  _tube([(a,.261,.162,.137),(b,-.408,.126,.165),(c,-.33-.453*l,.01+z,.124),(c-.05,-.412-.716*l,-.204+z,.098)],LIGHT if j%2==0 else SKIN)
  _tube([(c-.05,-.412-.716*l,-.204+z,.104),(c-.072,-.506-.811*l,-.373+z,.069),(c-.146,-.439-.858*l,-.708+z,.003)],HORN)
 _tube([(-.322,.29,0,.183),(-.708,-.13,-.073,.156),(-.907,-.482,-.218,.108),(-.744,-.721,-.427,.006)],LIGHT)
def _collar():
 for y,c in [(-.253,'#5d191e'),(-.211,'#e83a26'),(0,'#a91f1a'),(.19,'#ea5728')]:
   
  for j in range(28):
   a=j*pi/14
   box((1.36*sin(a),y,1.36*cos(a)),(.328,.153 if y else .35,.136),c,.025,(0,degrees(a),0))
 for j in range(12):
  a=j*pi/6
  ball((1.428*sin(a),-.023,1.429*cos(a)),.154,'#fda92d')
 for r,z,c in [(.402,1.434,'#ffb429'),(.318,1.49,'#9f4118'),(.253,1.536,'#ffd250')]:cyl((0,-.484,z),r,.083,c,(90,0,0))
def stefan(st,pos=(0,0,0),rot=0,s=1,pose='idle',u=.5):
 """Wysokość 10.7 m. Pozowanie w czasie u 0–1. Zwraca położenia dłoni w przestrzeni sceny."""
 t=st.t;bre=sin(t*3.8);pet=pose in ('pet','paw','sit','roof','up','fetch');sit=ease(u,.01,.597) if pose=='sit' else float(pet and pose not in ('roof','up','fetch'))
 attack=swing(u,.25,.96) if pose=='hit' else 0
 recoil=swing(u,.33,.98) if pose=='ouch' else 0
 fall=ease(u,.13,.96) if pose=='down' else 0
 cheer=ease(u,.23,.672) if pose=='paw' else 1 if pose=='up' else 0
 growl=swing(u,.15,.93) if pose=='roar' else 0
 rise=ease(u,.02,.57) if pose=='up' else 0
 y=-2.139*sit-2.85*fall+.091*bre+.69*growl
 if isinstance(rot,(int,float)):rot=(0,rot,0)
 hands=[]
 with group(pos,rot,s):
  # Tail
  spine=[]
  for j in range(12):
   f=j/11;p=pi*f
   a=sin(5.4*t-j*.238)
   spine.append((4.322*sin(1.59*f)+f*(.44*a+.68*pet),.36+(3.442+y)*(1-f)**4+1.79*f**3+f*a*(.27+.92*pet),-6*f+5.33*f**3-1.18,.52*(1-f)+.026))
  _tube(spine,SKIN)
  for j in range(2,11,2):
   x,yy,z,r=spine[j];_stem((x,yy,z),(x+.18,yy+r*2.7,z-.272),r*.62,.003,LIGHT)
  for r in (-1,1):
   with group(scale=(r,1,1)):
    hip=(.713,3.84+y,-.72);knee=(1.552+.676*sit,2.664-.956*sit-1.68*fall,.667+sit)
    ankle=(1.74+.34*sit,.611,-.273+1.176*sit)
    _limb(hip,knee,.793,.543);_limb(knee,ankle,.5,.324)
    ball(knee,(1.025,1.492,1.14),LIGHT,(42,0,-13))
    _stem(knee,(1.714,knee[1]+.663,knee[2]+.83),.264,.006,LIGHT)
    with group((ankle[0],0,ankle[2]),(0,18,0)):
     ball((0,.345,.328),(1.163,.801,1.668),SKIN)
     for j in range(-1,2):
      _tube([(j*.316,.308,.611,.233),(j*.394,.254,1.121,.189),(j*.444,.062,1.666-.155*abs(j),.005)],HORN)
  with group((0,3.774+y,-.59),(14*attack-17*recoil+41*fall,2.55*sin(t*1.7)+7*attack,4*attack-3.1*recoil)):
   ball((0,.66,0),(2.485,3.465,1.967),BLACK,(-3,0,0))
   ball((0,2.977,0),(3.822,3.654,2.382),SKIN,(-4,0,0))
   for r in (-1,1):
    with group(scale=(r,1,1)):
     for j in range(5):
      x=1.791-.145*j;h=3.33-.531*j
      _tube([(x-.14,h+.49,-.26,.322),(x,h,.493,.224),(x*.67,h-.303,1.18-.056*j,.134),(.59-.043*j,h-.697,1.362-.096*j,.026)],LIGHT if j%2==0 else '#49404c')
      _stem((x-.244,h+.23,0),(x+.945-j*.081,h+1.114-.182*j,-.446),.242,.003,SKIN)
     for j in range(2):
      a=sin(3*t+r+j);q=attack if r==1 else 0
      shoulder=(1.597-.356*j,3.558-j*1.666,-.093)
      elbow=(3.548-.78*j+.11*a-.523*q,2.012-1.419*j+.244*a+2.477*growl+1.713*cheer+2.898*q+.816*sit, -.36+1.254*j+1.42*q+.941*cheer)
      wrist=(4.499-1.76*j+.216*a-2.29*q-.393*sit,.392-1.537*j+.21*a+4.413*growl+3.475*cheer+2.484*q+1.746*sit+3.481*fall,1.031+.371*j+3.766*q+.67*sit+2.378*cheer)
      if pose=='paw':
       wrist=(wrist[0]-cheer*(2.578-1.024*j),wrist[1]-cheer*(3.74+.188*j),wrist[2]+cheer*1.94)
      if pose=='up':
       wrist=(wrist[0],wrist[1]+1.537*j+4.4*rise,wrist[2]+2.26+rise*3.1)
      _limb(shoulder,elbow,.589-.117*j,.33-.044*j)
      _limb(elbow,wrist,.366-.054*j,.24-.037*j)
      _stem((elbow[0]-.191,elbow[1],elbow[2]),(elbow[0]+.723,elbow[1]+.585,elbow[2]-.671),.252,.003,LIGHT)
      _stem((elbow[0],elbow[1],elbow[2]+.179),(wrist[0],wrist[1],wrist[2]+.171),.249,.097,LIGHT)
      with group(wrist,(-15+7*a-79*q-83*cheer-67*growl,17*a,13+22*growl+17*cheer),1.02-.178*j):
       hands.append(point());_claw(t+r+j)
   with group((0,3.54,.127),(11+9*sit-10*growl+6*attack,5*sin(t*2.16)-14*recoil,3.3*sin(1.86*t)+11*sit+22*recoil)):
    with group((0,.406,1.096),scale=(.97,.965,.972)):_jaw(t,.29+.067*bre+.668*growl+.352*attack-.178*sit,pose in ('ouch','hit','down') or pet,pet)
    if pose=='fetch':
     with group((0,-.55,3.319),(-5,12,83+6*sin(3*t)),1.071):
      _stem((0,-3.3,0),(0,3.3,0),.259,.125,'#855036')
      for i in range(3):
       _stem((0,1.9+i*.6,0),(0,4.4+i*.375,0),1.35-.31*i,.018,['#1a423a','#275c4c','#40735d'][i])
      for j in range(5):
       _stem((0,-2.83,0),(.57*sin(j*41),-3.68+.21*cos(j),.613*cos(j*41)),.122,.013,'#7c5235')
    if pet:
     with group((0,-1.843,1.135),(8,0,0),(1.18,1.283,1.111)):_collar()
 return hands

DEMON='waste claw reveal devour named lost lost2 respawn evade rocks fang rage back fear monster saved here hold second charge mount crack jaw fall lv2 chest collar mad reward turn tree sit paw four great'.split()
@lru_cache(None)
def _land(rift):
 start=len(items);rnd=Random(377)
 if not rift:
  box((0,-.179,0),(199,.341,199),'#73636a')
  for i in range(26):
   a=2*pi*rnd.random();d=rnd.uniform(1,20)
   with group((d*sin(a),0,d*cos(a)),(0,90+degrees(a),0)):
    _stem((-1,0,0),(rnd.uniform(.3,1.8),0,.1),.012,.03,'#413843')
    for j in range(2):
     x=rnd.uniform(.07,1.07);w=rnd.uniform(.097,.446)
     ball((x,.035,-.41+j*.69),(w,.45*w,.81*w),'#534d57',(11,14,24))
 for k in range(24):
  a=k*pi/12;x=35*sin(a);z=35*cos(a)
  h=rnd.uniform(7,24)
  for j in range(2):cone((x+j*2,h*.33,z),rnd.uniform(4.5,8),.13,(.7+.2*j)*h,'#544754' if j==0 else '#443748',(5+j*4,11,-7+17*j))
  for j in range(2):
   rr=rnd.uniform(.57,3.669)
   ball((x*.452,rr*.26,z*.523),(rr*1.17,rr,rr*1.883),'#554b58',(15,25*j,19))
 # Long bands of violet ash, lathed around the battlefield; a pale low eclipse.
 for j in range(9):
  for a in range(0,360,30):box((57*sin(radians(a)),-3+j*8,57*cos(radians(a))),(31,8.05,1),['#C5786E!','#c58175!','#a2646c!','#905567!','#724e65!','#59445b!','#4d3e56!','#3e374b!','#322d41!'][j],0,(0,a,0))
 cyl((0,67,0),57,3,'#322d41!')
 for j in range(39):
  a=rnd.uniform(0,pi*2);y=rnd.uniform(2,31)
  ball((43*sin(a),y,43*cos(a)),(rnd.uniform(5,20),rnd.uniform(.18,1.58),2.77),'#854f5c!' if j%2 else '#a55b60!',(0,-degrees(a),rnd.uniform(-6,6)))
 ball((-3.5,17,-39),13.3,'#ffd3ab!')
 ball((-3.14,17.42,-38.22),12.65,'#673646!')
 res=tuple(items[start:]);del items[start:];return res
def _waste(st,rift=False,clean=False):
 if clean:items.extend(x for x in _land(rift) if not (x[0]==1 and x[-1]>8))
 else:items.extend(_land(rift))
 st.night=.24
 t=st.t
 for i in range(34):
  y=(i*17.82+t*(.56+.041*(i%9)))%12.
  ball((7*sin(i*7.9)+.7*sin(t*2+i),y,-1+6*cos(i*83)+.39*sin(t+i*4)),(.035,.07,.031),'#ffbc81!' if i%2 else '#f68c60!',(0,0,-13))
def _shock(pt,x,s=1,c='#ffc88f!'):
 if not .005<x<.997:return
 with group(pt,scale=s):
  for j in range(15):
   a=2*pi*j/15
   d=(.5+.17*sin(j*77))*x*9
   w=(1-x)*.47
   ball((d*sin(a),w*.27,d*cos(a)),(d*.5,w,w*.5),c,(0,-degrees(a),0))
def _chips(pt,x,s=1,c='#78616c',spark=0):
 if not 0<x<.997:return
 with group(pt,scale=s):
  for j in range(18):
   a=j*6.283/18;d=(.42+.18*sin(14*j))*6*x
   h=(1.34+.85*sin(55*j))*4*x*(1-x)
   m=(1-x*.91)*(.222+.13*cos(j*57))
   if spark:cone((d*cos(a),h,d*sin(a)),m*.247,.001,m*4,'#ffd57b!',(j*223,56,123*cos(a)))
   else:box((d*cos(a),h,d*sin(a)),(m,m*.56,m*.85),c,m*.09,(j*87+x*355,j*17,23))
def _sh(x):return 0 if x<=0 else sin(34*x)*exp(-x*8)
def _k(st,p=(0,0,0),r=0,s=1,m='shock',sword=1,**kw):
 if sword and 'prop' not in kw:kw['prop']=[(1,wood,(14,0,-13),.96)]
 return st.cast('boy',p,r,s,m,**kw)
def _early(st,k,u):
 _waste(st)
 t=st.t;q=easeout(u,.02,.88);r=ease(u,.05,.79);sh=_sh(u-.27)
 if k=='waste':
  x=ease(u,.0,.27);h=5*(1-x)
  _k(st,(0,h,.17),(7*sh,2+11*u,7*sh),.86,'scared',arms=(115-102*x+20*sh,135-128*x),head=(11*x-32*r,14-44*u,8))
  _shock((0,0,0),(u-.26)*1.4);_chips((0,0,0),(u-.27)*1.4)
  st.camera((0,1.62+h*.37+.26*sh,0),4.45+5.331*r,15-27*r,6+17*r,-12+9*r+6*sh,7)
 elif k=='claw':
  x=ease(u,.142,.775);p=_sh(u-.25)+_sh(u-.7)
  _k(st,(.749,.08,-2.),-11,.835,'scared',arms=(18*x,5),head=(-12*x,-27*x,13*x))
  with group((-.34,-2.116+2.319*x,.251),(16,-6,191-17*r),1.482):
   _claw(t);_stem((0,.163,0),(0,1.88,0),.33,.435,SKIN)
  _chips((-.3,0,.25),(u-.14)*1.27,1.319)
  st.camera((-.247,.62+.811*r+.123*p,.43),4.22+.893*u,-16+31*r,2-8*r,4-8*r+2.99*p,8)
 elif k=='reveal':
  x=easeout(u,.034,.714);w=ease(u,.34,.995);v=swing(u,.14,.944)
  stefan(st,(0,-9.364*(1-x),0),6,1,'idle',u)
  _k(st,(-1.22,0,5.43),154,.853,'shock',arms=(22*x,17*x),head=(-37*x,0,-11))
  _chips((0,0,1),u,3.45);_shock((0,0,0),u,3.1)
  st.camera((.057,1.471+4.864*x+1.279*w,1.871),13.74+4.81*v-10*w,-14+27*r,-2-10*x,-5+11*x-8*w+1.2*sin(52*t)*v,2.1,focus=12+4*v-10*w)
 elif k=='devour':
  a=ease(u,0,.76);b=swing(u,.11,.843)
  stefan(st,pose='roar',u=u)
  _k(st,(.361,0,5),182,.864,'scared',arms=(25,14),head=(-41,7,0))
  st.camera((.055,7.128-.772*a,1.068),7.88+12.17*a,13-25*r,-13+3*r,-6+7*r+1.339*sin(49*t)*b,2.47)
 elif k=='named':
  _k(st,(0,0,.89),-7,.855,'smile',head=(-19+9*r,11-19*r,-8+11*r),look=(-.46,.86),wave=(30+88*r,0))
  st.camera((.023,1.394+.081*q,.87),3.254-.997*q,7-13*r,2-11*r,-4+6*r,12)
 elif k in ('lost','lost2','evade','rage','charge'):
  hit={'lost':.34,'lost2':.19,'evade':.54,'rage':.52,'charge':.56}[k]
  a=ease(u,max(.003,hit-.24),hit);b=easeout(u,hit,hit+.379);sh=_sh(u-hit)
  dodge=k in ('evade','charge');side=-1 if k in ('lost2','rage') else 1
  lift=swing(u,max(0,hit-.243),hit+.26) if dodge else 0
  z=.22+2.16*a
  stefan(st,(0,0,z),-6*side,1.,'hit',.072+.571*a+.32*b)
  x=side*(.694-3.52*lift) if dodge else side*(.35-8*b)
  h=(.21 if k=='evade' else 2.096)*lift if dodge else 4.12*b
  _k(st,(x,h,6.12+3*b*(not dodge)),(14-69*lift,179+105*lift,17*lift+453*b*(not dodge)),.919,'angry',arms=(11+27*a,6+69*lift),head=(-22,6,0))
  _chips((.16,.11,5.58),(u-hit)*2.46,2)
  _shock((.12,.025,5.742),(u-hit)*2.41,1.56)
  if k=='lost2':st.camera((x*.41,2.6+1.061*b+.43*sh,4.6),9.83-3.417*a+.412*sh,57-33*q,13,16+18*b+3*sh,4)
  elif k=='rage':st.camera((0,3.788+sh*.32,3.873),9.32-1.6*a,9-17*u,-13,6-12*a+9*sh,4)
  elif k=='charge':st.camera((0,3.648+.32*sh,4.198),12.91-3.31*a+3.33*b,51-22*r,-4,-12+24*q+7*sh,4)
  else:st.camera((x*.279,3.318+.18*sh-.718*a,4.564),11.247-4.19*a+3*b,25-33*r,-12+9*q,-4+9*r+7*sh,3)
 elif k=='respawn':
  x=easeout(u,.058,.448)
  _k(st,(0,.07,0),-20+59*r,.85*x+.004,'shock' if u<.56 else 'angry',head=(24-39*r,27-39*r,14-19*q),arms=(7+20*q,4),wave=(0,66*q))
  for j in range(24):
   a=j*pi/12+t*6;h=2.8*ease(u,0,.64)
   ball((.77*cos(a),h+.06*sin(j),.77*sin(a)),(.09,.198,.09),'#6bfff0!')
  _shock((0,0,0),u,1.16,'#82fff9!')
  st.camera((.025,1.105+.269*r,.19),6.427-3.401*q,-28+45*r,18-21*r,-8+13*r,6)
 elif k=='rocks':
  a=ease(u,.04,.5);b=easeout(u,.5,1.);p=_sh(u-.5)
  stefan(st,(-3,0,-7),32,.87,'hit',u)
  _k(st,(.928,.12,3),(13, -79,22-44*a+32*b),.946,'angry',arms=(6+29*a,44),head=(-12,2,-11),prop=[(1,wood,(86-137*a,0,-19),1.23)],wave=(0,118-78*a))
  with group((-7.712+6.315*a-9.83*b,5.67-3.867*a+8.37*b,-2.72+5.76*a-4.78*b),(212*u,39,22+152*u)):
   for j in range(6):box((.286*sin(12*j),.28*cos(17*j),.24*sin(9*j)),(2.42,2.041,2.63),'#625961' if j%2 else '#4c4a56',.46,(71*j,j*17,j*43))
  _chips((.12,1.63,3.51),(u-.485)*2,.79,spark=1)
  st.camera((-.16,2.24+.337*p+.621*b,2.364),8.711-2.962*a+2.776*b,-11+26*r,-7,-12+16*r+6*p,4)
 elif k in ('fang','jaw'):
  f=k=='fang';hit=.445 if f else .49
  a=easeout(u,.027,hit);b=ease(u,hit,1);p=_sh(u-hit)
  stefan(st,pose='ouch' if u>=hit else 'idle',u=.33+.657*b)
  _k(st,(-1.5+2.2*a-2.11*b,2.009+4.523*a-2.772*b,4.817-.911*a),(32-72*a+57*b,151+61*r,9+36*a-68*b),.9,'angry',int(f),arms=(71,22),head=(-14,-9,0),wave=(28,15+114*a))
  _chips((.719,7.51,3.546),(u-hit)*2,1.04,spark=1)
  if f and b>0:_stem((.704-.965*b,8.55+1.592*sin(pi*b)-3.346*b,3.74+1.41*b),(.44-1.24*b,8.076+2.018*sin(pi*b)-3.343*b,3.889+1.49*b),.159,.006,IVORY)
  st.camera((.055,4.12+3.125*a+.24*p-.724*b,2.932),11.544-6.327*a+2.171*b,21-42*r,-9,11-18*a+5*b+9*p,3.368)

def demon(st,k,u):
 if k in DEMON[:12] or k in ('jaw','charge'):return _early(st,k,u)
 return _end(st,k,u)
def _chest(u):
 # Rigid hinged chest with golden clasp and gems
 z='#f5b031';f='#78311d';g='#ffe288';m='#0ce9ca!'
 box((0,.49,0),(2.09,.953,1.336),f,.099)
 box((0,.97,0),(2.11,.074,1.366),z,.024)
 box((0,.995,0),(1.916,.061,1.19),'#3c1822',.015)
 for j in [-1,1]:
  box((.798*j,.514,0),(.184,1.012,1.42),z,.037)
  for y in (.16,.764):ball((.798*j,y,.726),.106,g)
 box((0,.129,0),(2.132,.135,1.387),z,.024)
 box((0,.77,.743),(.47,.47,.147),z,.037,(0,0,45))
 box((0,.77,.823),(.32,.32,.067),m,.029,(0,0,45))
 with group((0,1.012,-.653),(-109*u,0,0)):
  box((0,.175,.65),(2.114,.35,1.326),f,.087)
  for j in [-1,1]:box((.798*j,.185,.644),(.19,.388,1.407),z,.022)
  box((0,.346,.641),(2.134,.064,1.356),z,.021)
  box((0,.03,.669),(1.91,.132,1.202),'#ecd593!',.029)
def _final(st,k,u):
 t=st.t;l=st.lip;q=easeout(u,.05,.721);s=ease(u,.01,.891);sh=_sh(u-.23)
 if k=='lv2':
  _k(st,(0,.38*swing(u,.14,.561),0),3+9*sin(6*u),1,'smile',head=(7-22*q,-7,-13+18*s),arms=(134*q,145*q),voice=l,sword=0)
  for j in range(63):
   p=(u+.07*(j%10))%1;a=j*13+2*p
   ball((1.57*sin(a),.12+p*3.93,1.62*cos(a)-.648),(.077,.154,.046),'#ffdf67!',(55*j,12,22*j))
  st.camera((0,1.953+.33*q,0),4.841-1.621*q,12-24*s,4-12*q,-8+14*q,7)
 elif k in ('chest','collar','reward'):
  h=4*(1-ease(u,0,.231)) if k=='chest' else 0
  b=easeout(u,.513,.783) if k=='chest' else 1
  with group((0,h,0),(0,0,4*sh if k=='chest' else 0)):_chest(b)
  if k=='chest':
   _k(st,(.276,0,-1.148),-15,1.186,'shock',arms=(13+23*b,4+31*b),head=(-12+32*q,-14+14*s,3+6*sh),look=(0,-.8),sword=0)
   _chips((0,0,0),u-.23,.9)
   st.camera((.04,1.377+.211*sh+1.152*(1-q),.06),6.45-1.991*q,32-29*s,3+14*q,-8+11*s+4*sh,6)
  else:
   v=easeout(u,.18,.544) if k=='collar' else 1.
   with group((0,.952+.92*v+.097*sin(t*5),.251),(11,19*sin(4*t),-8),.518*v+.009):_collar()
   if k=='collar':st.camera((0,1.298+.552*v,.246),4.166-1.178*v,-24+39*s,15-11*s,7-12*q,8)
   else:
    _k(st,(-1.32,.006,-1.408),43,1.187,'shock',head=(12,13,9),look=(.6,-.6),arms=(9,65),sword=0)
    st.camera((-.603,2.387+.059*sin(t*3),-.301),5.921-.78*q,-17+27*s,12-15*s,2-8*q,4)
  for j in range(42):
   p=((u-(.612 if k=='chest' else .03))+.014*j)%1
   if k=='chest' and b<.24:continue
   a=29*j
   ball(((.54+p)*cos(a),1.118+p*2.568,(.67+p)*sin(a)),(.04,.04+.122*p,.04),'#ffe561!',(76,4,43*j))
 elif k in ('mad','turn','great','paw'):
  yaw=161*ease(u,.033,.991) if k=='turn' else 0
  mood={'mad':'angry','turn':'shock','great':'smile','paw':'smile'}[k]
  _k(st,(0,0,0),yaw,1,mood,sword=0,voice=l,head=(11-4*q if k=='mad' else -24+9*q,-16+31*q,11-16*s),arms=(23+37*q,13+45*q),wave=(30+40*s,43*q),look=(0,-.53 if k=='mad' else .6))
  if k=='mad':
   with group((-.441,1.329,.681),(6,13-24*q,-11+10*q),.326):_collar()
  elif k=='turn':
   stefan(st,(0,0,-14),-1,1,'fetch',.5)
  elif k=='great':
   for j in (-1,1):
    with group((1.533*j,1.813,.06),(0,0,-j*38),.685):_claw(t)
  st.camera((0,1.698+(.513*q if k=='turn' else .084*s),0),3.327-.994*q+(3.921*q if k=='turn' else .693 if k=='mad' else .144),-12+27*s,4-11*q,6-12*s,7)
 elif k=='tree':
  stefan(st,pose='fetch',u=u)
  _k(st,(-.573,0,5.21),141,1,'smile',head=(-54,6,0),sword=0)
  st.camera((.17,6.487+1.54*s,1.83),21.71-8.21*s,-27+32*s,-7,-5+8*s,3.8)
 elif k in ('sit','four'):
  p=ease(u,.51,.905) if k=='sit' else ease(u,.048,.921)
  _k(st,(-.541,0,6.496),152,1,'smile',head=(-49,7,-4),arms=(8,11+p*29),wave=(0,119-57*p),sword=0,voice=l)
  stefan(st,pose='sit' if k=='sit' else 'paw',u=p)
  st.camera((0,5.57-.844*p,2.776),15.43-1.98*s if k=='sit' else 15.18+.65*p,-23+24*s if k=='sit' else 1-3*s,-9+2*s,5-11*s,2.899)
def _end(st,k,u):
 from bohater import champ
 t=st.t;q=easeout(u,.027,.715);r=ease(u,.08,.865);l=st.lip
 _waste(st,k=='crack',k=='four')
 if k=='back':
  x=easeout(u,.02,.307)
  stefan(st,(0,0,-7.2),11,.91,'idle',u)
  for i,sig in enumerate([-1,1]):
   with group((sig*.806,0,2.151),(0,113+43*q,-17+17*q),x+.001):
    if i:champ(st,m='shock',head=(-19,4,11))
    else:_k(st,m='smile',head=(-27,12,9))
  _shock((0,0,2.115),(u-.13)*1.25,1.16,'#82fff9!')
  st.camera((0,2.516+1.194*r,.227),7.06+2.218*q,24-20*r,-5-6*r,-12+13*q,4)
 elif k in ('fear','monster','saved','here','hold','second'):
  crouch=ease(u,.289,.606) if k=='fear' else 1
  hero=k in ('here','second')
  champ(st,(-.785,-.617*crouch,0),9+11*r,1.023,'scared' if k in ('fear','saved','monster') else 'shock',head=(-31+33*r*(k in ('hold','monster')),9+23*r*(k in ('hold','monster')),6+11*sin(6*u)),arms=(7+20*q,13+42*r+19*sin(5*u)),wave=(21+31*q,3+36*r),voice=l if not hero else 0)
  _k(st,(.876,.014,-.008),-21,1,'smile' if hero else 'sad',head=(6+12*q,-15+19*sin(6*u),-6+12*r),arms=(14+27*q,11),wave=(69*q,3),voice=l if hero else 0)
  if k=='fear':st.camera((0,1.674-.262*crouch+.147*_sh(u-.58),0),6.331-1.059*q,8-22*r,-4,7-13*q,5)
  elif k=='saved':st.camera((-.743,1.221+.09*r,.014),3.316-.654*q,16-21*r,16-9*r,3-7*r,7)
  elif k=='monster':st.camera((-.738+.34*r,1.31,0),2.886+1.447*r,-12+22*r,4+4*q,3-11*r,5)
  elif k=='hold':st.camera((-.42+.291*q,1.23+.206*q,0),4.73-.227*q,37-21*r,7,-7+11*q,7)
  elif k=='here':st.camera((.836,1.696-.06*q,0),3.624-.989*q,-25+12*r,8,7-11*r,9)
  else:st.camera((.694,1.577+.037*q,0),3.947-.721*q,6-24*r,-4+6*r,-6+10*q,7)
 elif k=='mount':
  # Plate tectonics in miniature; a travelling impact crosses the lake.
  v=ease(u,.584,.916)
  cyl((0,0,1),6.786*(1-.986*v),.122,'#57c2c3')
  for j in range(3):
   a=[.21,.39,.51][j];x=(j-1)*3.11;z=-3.441+1.78*j
   b=ease(u,a,a+.273)
   for i in range(3):cone((x+.411*i,2.22-5.7*b,z-.371*i),2.648-.416*i,.046,5.718+i*.431,'#474251' if i!=1 else '#786874',(i*9,13,7-11*i+49*b))
   _chips((x,2.734,z),(u-a)*2.87,1.81)
  for j in range(9):
   a=j*6.28/9
   b=ease(u,.63,.876)
   ball((3.532*sin(a),-1.876+3.61*b,.792+3.481*cos(a)),(2.449*b,3*b,2*b),'#c4c6cf')
  x=12*r-6
  stefan(st,(x,2.26+sin(11*u),1),73,.268,'hit',u)
  _k(st,(x+1.021,3.94+sin(11*u),1.83),-91,.439,'angry',wave=(88,79))
  st.camera((x*.569,2.351-.541*r,.26),16.66-4.12*q+2.453*r,-41+56*r,11+25*r,-14+24*r,5)
 elif k=='crack':
  v=ease(u,.262,.638)
  box((0,-3.93,0),(110,.621,110),'#ff6530!')
  for a in range(-9,10):
   dx=.341*sin(a*37)
   for j in (-1,1):
    box((j*(9+1.338*v)+dx,-1.647,1.531*a),(18.,3.248,1.596),'#796871',.04)
    box((j*(.192+1.338*v)+dx,-1.581,1.531*a),(.281,2.578,1.527),'#a2372e')
   _chips((dx,0,1.531*a),(u-.249-.023*a)*1.971,.74)
  stefan(st,(-2.798,.027,-2.16),72,.418,'roar',u)
  _k(st,(1.02+2*v,.047,1.99),-121,.7,'angry')
  st.camera((.02,0,.113),7.866+11.761*r,-5+19*r,24+47*r,7-14*r,4)
 elif k=='fall':
  v=ease(u,.08,.684);sh=_sh(u-.67)
  stefan(st,(0,-.729*v,0),-11,1,'down',.13+.83*v)
  _k(st,(-1.3,1.68*(1-v),6.665),153,1,'smile',arms=(22,51),head=(-25+18*v,16,5))
  _chips((0,.123,3.42),(u-.621)*2.399,2.198)
  _shock((0,.07,2.521),(u-.612)*2.519,1.981)
  st.camera((0,5.424-2.877*v+.447*sh,2.789),14.591-2.21*r,31-13*r,2+14*r,9-17*r+8*sh,3)
 else:_final(st,k,u)
