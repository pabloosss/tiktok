"""Kacper, promocja i atak na miasto. Oś Y do góry, plus Z w stronę widza."""
from stage import *
from rules import car
from common import sword,shield

mrok='#14101d'; biel='#ffedd6'; rdza='#8b2631'; skora='#492c42'; dym='#313245'
blask='#fc3036!'; ogien='#ffab53!'; kosc='#d7b59d'; cien='#704050'; krwa='#ba3642'

def pas(a,b,wa,wb,c):
 x,y,z=(v-w for v,w in zip(b,a));l=hypot(x,y,z)
 if l>.001:cone(tuple(.5*(v+w) for v,w in zip(a,b)),wa,wb,l,c,(degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
def sciegno(c,*args):
 for i,((x,y,z,r),(X,Y,Z,R)) in enumerate(zip(args,args[1:])):
  if i:ball((x,y,z),r*2,c)
  pas((x,y,z),(X,Y,Z),r,R,c)
def paszcza(t,roar=0):
 # One living eye behind a cracked enamel crown
 g=.67+.19*sin(4*t)+.42*roar
 ball((0,.73,-.71),(3.36,2.38,4.49),mrok,(-15,0,0))
 ball((0,.49,-.41),(3.08,2.51,4.57),kosc,(-13,0,0))
 for j in [-1,1]:
  ball((1.13*j,.27,-.11),(1.05,1.56,3.54),skora,(-4,7*j,0))
  sciegno(kosc,(1.25*j,.24,.64,.44),(1.8*j,.63,-.52,.38),(2.15*j,1.39,-1.38,.22),(2.36*j,2.41,-1.84,.01))
  sciegno(cien,(1.17*j,.33,-.28,.51),(1.94*j,.25,-1.25,.25),(2.44*j,.86,-2.14,.005))
  for i in range(3):
   sciegno('#958393',(1.13*j,.1-.19*i,.76,.14),(1.72*j,.2-.19*i,-.41,.09),(2.1*j,.56-.24*i,-1.13,.01))
  sciegno('#ffe5bd',(.13*j,.83,1.68,.22),(.94*j,1.29,.97,.31),(1.36*j,1.52,-.72,.24),(1.51*j,1.89,-1.64,.01))
 ball((0,.41,1.25),(2.59,1.72,1.1),mrok,(11,0,0))
 ball((0,.39,1.54),(1.82,1.48,.8),rdza)
 ball((0,.39,1.61),(1.48,1.26,.87),blask)
 with group((0,.39,1.61),(9+7*cos(t*5),9*sin(t*4.2),0)):
  ball((0,0,.37),(.88,.9,.24),ogien)
  ball((0,0,.47),(.61,.68,.12),'#fff7c0!')
  ball((0,0,.52),(.109,.679,.092),mrok)
  ball((-.1,.22,.528),.111,'#fff!')
 for j in [-1,1]:
  ball((.78*j,1.03,1.23),(1.96,.52,1.09),kosc,(17,j*28,j*25))
  ball((.384*j,-.49,1.28),(1.37,.68,1.31),skora,(0,0,j*7))
  for i in range(3):
   ball((j*(.61+.181*i),-.34-.022*i,1.84-.087*i),(.084,.13,.057),mrok)
 # articulated lower jaw
 ball((0,-.939-.36*g,.75),(2.32,1.12+g,1.62),mrok)
 with group((0,-.879,-.095),(21+18*g,0,0)):
  ball((0,-.343,1.06),(2.05,.81,2.67),skora)
  ball((0,-.006,1.12),(1.92,.351,2.53),rdza)
  ball((0,.166,1.06),(1.23,.33,1.99),krwa)
  for i in range(-5,6):
   z=2.16-.042*i*i;d=.48+.31*(abs(i)==4)+.04*sin(42*i)
   pas((i*.166,.067,z),(i*.146,d,z+.069),.12,.008,biel)
  for j in [-1,1]:
   sciegno(cien,(j*.626,-.44,1.86,.125),(j*.709,-.84,1.11,.1),(j*.795,-1.05,.75,.003))
 for i in range(-5,6):
  z=1.859-.038*i*i;d=.47+.508*(abs(i)==4)+.114*sin(17*i)
  pas((i*.202,-.583,z),(i*.182,-.628-d,z+.19),.14,.003,biel)
 for j in [-1,1]:
  sciegno(kosc,(1.1*j,-.29,.84,.285),(1.279*j,-1,1.43,.166),(1.056*j,-1.93,1.76,.008))
  sciegno(cien,(1.24*j,-.31,.91,.205),(1.523*j,-1.152,.986,.15),(1.322*j,-1.67,.837,.09),(.941*j,-2.17,.54+.35*sin(t*7+j),.002))
def piesc(t,j,grip=.9):
 ball((0,0,0),(2.15,2.179,2.03),skora)
 for i in range(4):
  x=(i-1.5)*.51
  with group((x,-x*x*.55,.66),(-8,0,x*9)):
   ball((0,0,.159),(.683,1.44,.937),cien)
   ball((0,.383,.146),(.728,.845,.914),skora)
   ball((0,.41,.536),(.303,.452,.227),rdza,(0,0,x*41))
   with group((0,-.392,.223),(grip*73,0,0)):
    sciegno(skora,(0,.022,-.007,.312),(0,-.58,.118,.24),(0,-.916,.132,.197))
    sciegno(kosc,(0,-.896,.145,.182),(0,-1.37,-.04,.082),(0,-1.67,-.29,.007))
 sciegno(skora,(-j*.7,.1,0,.49),(-j*1.04,-.48,.36,.33),(-j*.67,-.87,.76,.255))
 sciegno(kosc,(-j*.67,-.87,.76,.24),(-j*.38,-.948,.721,.18),(j*.075,-1.029,.62,.007))
def cyklop(st,pos=(0,0,0),rot=0,s=1,roar=0,aim=0,L=None,R=None,grip=.88):
 t=st.t;w=sin(t*3);a=sin(t*2.35)
 with group(pos,(0,rot,0) if isinstance(rot,(int,float)) else rot,s):
  ball((0,3.43,-.35),(2.63,3.95,2.38),skora,(-21,0,0))
  for j in (-1,1):
   leg=.35+.33*j
   sciegno(skora,(.62*j,2.97,-.45,.75),(1.37*j,1.82,leg,.654),(1.44*j,.71,-.18,.38),(1.52*j,.306,leg,.38))
   ball((j*1.462,.375,leg), (1.317,.784,1.71),mrok)
   for i in (-1,0,1):pas((j*1.462+i*.337,.39,leg+.49),(j*1.462+i*.485,.093,leg+1.229),.253,.011,kosc)
   ball((j*1.378,1.922,leg+.21),(.921,1.428,1.012),cien,(-26,0,19*j))
  with group((0,3.55+.079*w,-.24),(4+2*a+aim*.32,3*w,2*a)):
   ball((0,1.439,-.03),(4.08,3.65,2.921),skora)
   ball((0,2.023,.122),(3.1,3.98,2.934),dym,(-14,0,0))
   for j in (-1,1):
    for i in range(5):
     k=i/5
     sciegno(cien,(j*(1.71-.48*k),1.42-.26*i,.082,.32),(j*(1.61-.55*k),.92-.26*i,.883,.207),(j*(.21+.53*k),.53-.35*i,1.24-.341*k,.025))
     if i<3:sciegno(krwa,(j*(1.475-.38*k),.906-.285*i,.944,.07),(j*1.072,.53-.302*i,1.091-.13*k,.095),(j*.55,.445-.28*i,1.17,.015))
    for i in range(4):
     x=(.94+.49*i)*j
     sciegno(cien,(x,2.3-.1*i,-.311,.41),(1.19*x,2.979-.124*i,-.79,.215),(1.57*x,3.94-.239*i,-1.26,.013))
    ball((j*2,1.574,0),(1.97,1.935,2.034),skora)
    sh=(j*2.121,1.531,.087)
    mo=(j*(2.966+.15*w),-1.415+.224*sin(t*2+j),1.501+.32*cos(t*3+j))
    target=L if j==-1 else R
    if target is not None:
     fx,fy,fz,b=target
     fx,fy,fz=(i*b+n*(1-b) for i,n in zip((fx,fy-3.55,fz),mo))
    else:fx,fy,fz=mo
    el=(.53*fx+1.473*j,.51*fy+.531,.525*fz-.987)
    sciegno(skora,(*sh,.81),(*el,.584),(fx,fy,fz,.91))
    ball((el[0]+j*.17,el[1],el[2]),(1.64,1.53,1.66),cien)
    pas((el[0]+j*.34,el[1]+.23,el[2]),(el[0]+j*1.035,el[1]+1.21,el[2]-.66),.41,.012,kosc)
    with group((fx,fy,fz),(-10,j*9,-11*j)):piesc(t,j,grip)
   with group((0,2.917+.052*w,1.076),(8+aim+4*w,5*a,-4+5*w)):paszcza(t,roar)
ATAK='pizza shop alarm portal smash army champ toss catch okay run small what fist quake bag pizza1 pizza2 promo hit gone xp block ofcourse who name trainer stef which'.split()
def build_tower(idx):
 h=12+4*(idx%4)
 col=('#466389','#697d94','#9595a1','#466489')[idx%4]
 box((0,h/2,0),(5,h,5),col,.075)
 for x in (-1.9,1.9):box((x,h/2,0),(.32,h+.43,5.1),'#a2bfce')
 for x in (-1,1):
  for i in range(1,int(h*.59)):
   y=i*1.6
   box((0,y,2.52*x),(4.78,1.02,.089),'#294467')
   box((2.52*x,y,0),(.081,1.02,4.76),'#34516a')
   if (11*i+5*idx)%10 <4:
    box((x*1.03,y,2.577*x),(.65,.94,.06),'#ffc369!')
    box((2.574*x,y,-.92*x),(.09,.92,.75),'#ffb64e!')
 box((0,h+.1,0),(5.17,.23,5.21),'#223543')
 box((.7,h+.92,.5),(1.6,1.69,1.3),'#566980')
 cyl((.9,h+2.42,.54),.062,2.7,'#8090b3')
 ball((.9,h+3.851,.54),.178,blask)
@lru_cache(None)
def blocks():
 start=len(items)
 box((0,-.153,0),(210,.19,210),'#41455a')
 for j in range(-10,10):box((0,-.057,2.085*j),(.122,.024,1.17),'#e1ddc2')
 for s in (-1,1):
  box((s*7.82,.017,0),(3.18,.164,55),'#91a7b3')
  box((s*5.91,-.06,0),(.091,.018,52),'#c3d1c1')
  for i in range(-5,5):
   x=7.1*s;z=i*5.5
   if i>2:continue
   box((6.31*s,.093,z),(.23,.193,5.4),'#fbb438' if i%2 else '#292a3c')
   cyl((x,2.41,z),.075,4.81,'#354667')
   box((x-.46*s,4.76,z),(1.27,.125,.23),'#223551')
   box((x-.81*s,4.65,z),(.71,.076,.24),'#fee6ac!')
   with group((s*11.31,0,z)):build_tower((i*3+s)%4)
  for i in (-2,-1,0,1,2):
   if s==-1:
    with group((5.27*i,.01,26*s),scale=(1,.45 if i==0 else .8,1)):build_tower((i+s)%4)
 out=tuple(items[start:]);del items[start:];return out
def street(st,broken=False,cars=True):
 st.night=.24
 items.extend(blocks())
 if broken:
  for i in range(50):
   v=i*2.479
   x=sin(v)*(2.2+i%4);z=cos(v)*6.1
   box((x,.023,z),(.35+(i%7)*.055,.15+.04*(i%9),.43),('#2f3241','#69758c','#524958')[i%3],.019,(31*i,22*i,-i*57))
  for i in range(12):
   with group(rot=(0,i*30+6*sin(12*i),0)):
    box((0,-.037,2.76),(.077,.031,4.995),'#121324',0,(0,2,0))
    box((.387,-.04,3.8),(.061,.041,1.82),'#151622',0,(0,28,0))
 if cars:
  car(st,4.38,-4.95,'#832532')
  with group((-4.44,0,-6.12),(0,177,0)):car(st,0,0,'#ccb457')
 for i in range(27):
  z=-5.4+.98*sin(10*i);x=4.4*cos(i*46+st.t*.5)
  f=(st.t*(.47+.001*i)+.378*i)%1
  ball((x,7.4*f,z),(.044,.109,.04),ogien if i%2 else biel,(0,0,34))
def disk(t,pos=(0,5,-12),size=1):
 with group(pos,(0,0,22*t),size):
  for j,c in enumerate(('#7e1d31',blask,'#e93635!','#fe932c!','#f84c24!','#931933!','#731e36!','#45152d!','#24152c!')):
   cyl((0,0,j*.029),6.32-.291*j,.041,c,(90,0,0))
  for i in range(36):
   with group(rot=(0,0,i*10)):
    r=6.273+.321*sin(i*35+t*3.1)
    pas((.16,r-.372,.213),(-.78,r+.882+.611*cos(i*63+t*5),.185),.195,.012,blask if i%2 else '#d53222!')
    if i%2==0:
     with group(rot=(0,0,-t*112)):
      box((0,r-.722,.21),(.612,.094,.035),'#fffecc!',.02)
def rubble(u,x=0,y=0,z=0,s=1,n=36):
 for j in range(n):
  a=j*2.4;r=(.127+.193*(j%20))*s;f=3*u-3.2*u*u
  d=s*(.143+.022*(j%9))
  box((x+r*cos(a)*(u+.13),y+f*(.53+(j%8)*.635)*s,z+r*sin(a)*(u+.13)),(d,d*1.43,d*.61),('#516069','#383c4e','#db773e','#727d8f')[j%4],.014,(u*370+j*2,u*157+73*j,u*403+j*97))
def pie():
 cyl((0,0,0),.518,.106,'#b7602b')
 cyl((0,.04,0),.509,.071,'#eb9c4a')
 cyl((0,.073,0),.449,.044,'#c74426')
 cyl((0,.092,0),.427,.038,'#ffcc6a')
 for j in range(12):
  r=.319 if j<9 else .131;a=j*2*pi/(9 if j<9 else 3)
  cyl((r*cos(a),.128,r*sin(a)),.078,.024,'#b6321c')
 for j in range(5):box((0,.112,0),(.866,.006,.009),'#ae5441',0,(0,36*j,0))
def carton():
 box((0,0,0),(1.19,.172,1.192),'#e8c490',.021)
 box((0,.067,0),(1.205,.09,1.201),'#fff2dc',.019)
 for j in range(10):
  box(((j-4.5)*.116,.031,.604),(.099,.121,.009),'#b84533' if j%2 else '#1c6b57')
 for i in [-1,1]:box((.502*i,.117,0),(.108,.019,1.17),'#1c7756' if i<0 else '#be4135')
 with group((0,.095,0),scale=(.74,.35,.74)):pie()
def folie(t,opening=0):
 with group((0,-.524,-.021),scale=.683):
  for i in (-1,1):
   box((i*.572,.09,0),(.112,.396,.89),'#e6e1d5',.045)
   for j in (-1,1):
    rod((i*.56,.246,.381*j),(.049*i,.815,j*.119),.031,'#ebecdd')
  for i in (0,1): 
   if i==0 or opening<.73:
    with group((0,.196*i+.19*opening*i,opening*i*.5),(6*opening,i*6,7*i*opening)):carton()
def market(st,k,u):
 q=easeout(u,.08,.91);t=st.t
 street(st)
 box((0,2.15,-3),(12,4.4,.74),'#245257')
 for i in range(-4,5):
  x=1.36*i
  box((x,1.61,-2.61),(1.31,3.15,.048),'#578689')
  box((x,2.96,-2.56),(1.18,.055,.05),'#ffe8b0!')
  for j in range(6):
   z=-2.56+j*.237;y=3.63-.251*(j/5)**2
   box((x,y,z),(1.376,.115,.255),'#c94329' if i%2 else '#f7d8ac',.022,(5,0,0))
  box((x,3.203,-1.294),(1.372,.462,.197),'#bf4027' if i%2 else '#f7d8ac',.077)
 for idx in [-1,1]:
  with group((idx*1.737,1.173,-1.464),(66,-idx*13,0),1.879):pie()
 with group((0,3.918,-1.253),(90,0,-47)):
  cyl((0,0,0),.711,.151,'#ffcb71')
  cyl((0,.083,0),.619,.091,'#aa3524')
  for j in (-1,1):
   cyl((.259*j,.151,-.193*j),.122,.082,'#fff6d2!')
  box((0,.191,0),(.094,.082,.941),'#fff6d2!')
 if k=='pizza':
  z=-1.118+1.904*u
  st.cast('boy',(0,0,z),-6+11*q,1,'smile',(7,10),walk=sin(t*10),head=(-12+10*q,14-23*q,3),look=(.23,-.27),prop=[(1,lambda:folie(t),(0,0,0),1)])
  st.camera((0,2.056-.361*q,z-.123),6.07-1.715*q,9-17*u,4-11*q,4-6*q,6)
 else:
  h=st.cast('boy',(-.045,0,0),4,1,'laugh',(17,41),head=(11,4,-4),look=(.19,-.71),wave=(9,83))
  with group((-.006,.713,.73),(24-13*q,8-13*u,-6),1.31):
   carton()
   with group((0,.181,0),(-3-7*q,11,-1)):carton()
  st.camera((0,1.13+.369*q,.48),2.665+.617*u,-5-12*u,38-26*q,-9+12*u,7)
def attack(st,k,u):
 from bohater import champ
 sky='#7a686b!' if k in ['portal','smash','army','champ','toss','catch','okay','run','small','what','fist','quake','bag','pizza1','pizza2','promo','hit'] else '#8399aa!'
 ball((0,0,0),210,sky)
 q=easeout(u,.05,.79);t=st.t;w=sin(t*3);A=sin(t*8);lip=st.lip
 if k in ['pizza','shop']:return market(st,k,u)
 if k=='alarm':
  street(st)
  st.night=.24+.39*q
  h=st.cast('boy',(0,0,.82*u),-3+17*q,1,'smile' if q<.21 else 'sad',(13,18),head=(4-25*q,8-37*q,4),look=(-.45,.81),walk=(1-q)*A,prop=[(1,lambda:folie(t),(0,0,0),1)])
  with group((-1.164,2.52,-.65)):
   cyl((0,-1.333,0),.044,2.67,'#343c51')
   box((0,0,0),(.66,.62,.316),'#43466a',.106)
   cyl((0,0,.154),.247,.15,blask if sin(t*18)>0 else '#722531',(90,0,0))
   box((0,.353,.03),(.689,.096,.441),'#21313e',.035)
  st.camera((-.42+.36*q,2.05-.26*q,.82*u),5.41-2.01*q,14-23*u,6-16*q,3-7*q,6)
  return
 if k=='portal':
  street(st);st.night=.65
  z=ease(u,.24,.911)
  disk(t,(0,6,-11),.063+1.36*easeout(u,.03,.63))
  if u>.24:cyklop(st,(0,.5+1.01*z,-9.6+3.03*z),-10+14*z,.143+z*1.117,roar=z)
  st.camera((0,6.32-.32*z,-5),20.041-8.28*u,6-9*z,-19+13*q,-15+19*u,5)
  return
 if k=='smash':
  st.night=.38
  twist=ease(u,.104,.43);collapse=clip((u-.39)/.61);j=wob(u,.4)
  box((0,-.343,0),(90,.493,90),'#333847')
  disk(t,(0,6,-14),1.2)
  cyklop(st,(-1,0,-6),-27+51*twist,1.411,1,7,R=(-1+3.5*twist,6,6,.86))
  for i in range(-3,4):
   x=2.03*i
   v=clip((collapse-.05*(3-i))/.7)
   with group((x,-v**2*5.31,1.18+(i%2)),(v*49,9*i,65*v+.4),(.383,.3,.36)):
    build_tower(i%4)
  if collapse>0:rubble(collapse,0,4,.93,2.33,81)
  st.camera((-.56+1.42*twist,5.75-.61*u+j*.26,.58),15.981+3.4*u,9-22*u,-13+19*u,-7+12*u+9*j,4)
  return
 if k=='army':
  street(st,True);st.night=.524;disk(t)
  cyklop(st,(0,0,-6),1,1.134,1,16,L=(-1,6.531,3.8,q),R=(1.68,6.591,3.7,q))
  for i in range(18):
   j=i%5;d=i//5
   x=(j-2.21)*1.664+.31*(d%2)
   z=2.34+d*2.114-2.051*u
   if abs(x)<.79 and d>0:continue
   with group((x,.047,z),(0,185+13*sin(i*25),0),.79):
    col=('#6685a6','#9a4f54','#326e72','#728432')[i%4]
    ball((0,1.88,0),(1.07,1.002,.96),'#969399')
    box((0,1.165,0),(.87,.86,.54),col,.071)
    box((0,1.98,-.38),(.219,.85,.29),col,.041)
    for s in (-1,1):
     with group((.235*s,.78,0),(44*sin(13*t+i)*s,0,0)):box((0,-.35,0),(.411,.717,.416),'#22344f',.03)
     ball((s*.575,1.28,0),(.511,.68,.542),'#b2b4c5')
    with group((-.608,1.34,.173),(-32,0,-27+19*sin(i+t*6)),1.28):sword()
  st.camera((0,3.17+.38*u,-3.1),12.79-2.7*u,9-14*u,-8-4*q,-4+7*q,4)
  return
 if k in ['champ','toss','catch','okay','run','small','what']:
  street(st,True);st.night=.38;disk(t)
  if k=='champ':
   cyklop(st,(.42,0,-6.47),0,1.01,1,12,R=(.83,2.934,4.27,q))
   champ(st,(0,0,0),-8+13*q,1.05,'angry' if u<.53 else 'scared',head=(-6-11*q,17-49*q,6),look=(-.61,.71),arms=(7,19))
   for j in [-1,1]:
    with group((j*1.16,.145,-1.16),(-84,j*19,42),1.03):shield()
    with group((.34*j,.017,-2.14),(-91,19,j*24),1.24):sword()
   st.camera((0,2.2-.44*q,-.234),5.978-2.121*q,18-25*q,-15+9*u,-7+13*q,6)
  elif k=='toss':
   swing1=ease(u,.031,.341);h=ease(u,.312,.57);m=clip((u-.56)/.44)
   px=2.611-2.04*h;py=2.67+3.28*swing1-1.11*h;pz=4.042+1.97*h
   cyklop(st,(0,0,-6),0,1,1,4,R=(px,py,pz,1),grip=.9-.82*h)
   champ(st,(px-1.44*m,py+.15-2.586*m*m,pz-5.67+5.33*m),(-32*h+203*m,-12+284*m,154-56*h+113*m),1.093,'scared',arms=(69,103))
   st.camera((px*.72-.71*m,py-.255-.988*m,pz-5.73+3.02*m),10.731-5.221*u,24-29*h,5-16*u,8-13*h,5)
  elif k=='catch':
   z=easeout(u,0,.327);b=ease(u,.06,.33)
   p=st.cast('boy',(-.663,0,0),29,1,'neutral',(10,10+75*b),head=(4-14*b,21,-4),look=(.81,.16),prop=[(0,lambda:folie(t),(0,0,0),1)])
   champ(st,(p[1][0]+1.51+3.71*(1-z),p[1][1]+.319+1.56*(1-z),p[1][2]-.11),(-11,5,85+53*(1-z)+wob(u,.33)*19),.88,'shock',arms=(38,15))
   st.camera((.199,1.583+.227*(1-z),0),7.745-1.26*u,5-9*q,9-15*q,-6+11*q,5)
  elif k in ('okay','small'):
   st.cast('boy',(-.089,0,0),19,1,'neutral' if k=='okay' else 'sad',(14,63-29*q if k=='small' else 76),head=(-6-7*q,24-17*q,-6+11*q),look=(.65,.23+q*.41),voice=lip,prop=[(0,lambda:folie(t),(0,0,0),1)])
   st.camera((.025,1.762,.15),3.22-.581*q,25+13*u,3-6*q,-3+6*u,8)
  else:
   v=1 if k=='what' else 0
   champ(st,(0,0,0),-19,1.04,'shock' if v else 'scared',head=(7-18*q,-11+32*sin(t*5)*(1-v),8*w),look=(-.54,.27),voice=lip,arms=(32,91+57*q))
   st.camera((0,1.89+.084*q,.16),3.29-.51*u-v*.83,-24+11*q,9-16*q,7-13*q,6)
  return
 if k=='fist':
  street(st,True);st.night=.52;disk(t)
  v=ease(u,.01,.46);h=ease(u,.48,.766);r=wob(u,.768)
  st.cast('boy',(0,0,.4),28,1,'sad',(14,7),head=(-17,-25,0),look=(.35,.67),prop=[(0,lambda:folie(t),(0,0,0),1)])
  cyklop(st,(0,0,-4),4,1,1,12,R=(2.212+.67*v-2.84*h,4.031+3.46*v-5.22*h,2.733+1.822*h,1))
  st.camera((.206,3.737+1.087*v-3.151*h+.38*r,-.32+1.221*h),9.643+1.741*v-4.91*h,16+12*h,-11+6*h,-13+13*v+14*r,6)
  return
 if k=='quake':
  street(st,True,False);st.night=.41;disk(t)
  v=clip((u-.063)/.937);r=wob(u,.109);h=ease(u,.32,.94)
  cyklop(st,(0,0,-4),3,1,1,13,R=(.17+2.42*h,2.243+2.857*h,4.598-.38*h,1))
  st.cast('boy',(0,0,.43),-4,1,'sad',(19,14),head=(-7,8,2))
  for j in (-1,1):
   with group((j*(4.469-2.41*v),.34+(6.75+j)*(4.616*v-4.242*v*v),-3+1.6*v+j*.741),(j*347*v,28*j+82*u,183*v)):
    car(st,0,0,'#832532' if j==1 else '#ccb457',980*v)
  rubble(v,0,0,.65,1.53,64)
  for i in range(19):
   a=i*2.381
   ball((cos(a)*(1+v*5.7),v*(3+1.3*sin(6*i)),.3+sin(a)*(1+v*3.1)),.27+1.32*sin(pi*v),'#878490')
  st.camera((.16*r,2.166+1.867*v+.13*r,0),10.364+4.745*v,16-26*u,10-16*u,9*r+6-12*v,4)
  return
 if k in ['bag','pizza1','pizza2','promo']:
  street(st,True)
  if k=='bag':
   for j in range(12):
    ball(((j%2-.5)*(1.67+u*3.171),.37+.4*(j%5)+u,1.879-.52*j),1.978-.732*q,'#959398')
   h=st.cast('boy',(0,0,.221),9,1,'sad',(18,21),wave=(9,11+69*q),head=(11+13*q,25,-5),look=(.62,-.89))
   with group(h[1],(0,7,-24+14*q)):folie(t,.36*q)
   st.camera((.31,1.16+.19*q,.27),3.619-.893*q,33-9*u,16+8*q,-8+11*q,6)
  if k=='pizza1':
   f=clip(u/.452);v=wob(u,.454)
   with group((-.56,-.01,-.54),(-5,17,-2)):carton()
   with group((.124,.691*(1-f*f)+.008+v*.211,.073+.11*f),(-62+62*f+18*v,26+96*u,26-26*f)):
    pie()
   st.camera((.034,.137+.515*(1-f*f),.094),2.627-.469*q,31-49*u,49-20*q,4-11*u,7)
  if k=='pizza2':
   v=ease(u,.116,.416);r=wob(u,.412)
   with group((0,.012,.17),scale=(1,1-.87*v,1)):pie()
   with group((0,2.572*(1-v)+.039,-.24)):
    ball((0,.451,-.211),(1.422,.96,1.96),skora)
    sciegno(skora,(0,2.68,-.076,.65),(0,.93,-.643,.52),(0,.452,-.041,.553))
    for j in (-1,0,1):pas((j*.362,.386,.134),(j*.532,.057,.978-.13*abs(j)),.244,.003,kosc)
   if v>.92:
    for j in range(29):
     m=clip((u-.396)*2)
     ball((cos(j*2.39)*(.45+.862*m),.041+(2*m-2*m*m)*(.22+.147*(j%6)),.114+sin(j*2.39)*(.56+.556*m)),.041+.015*(j%6),'#d2422f' if j%2 else '#ffb341')
   st.camera((.06,.561-.189*v,.16),3.11-.218*q,-20+16*u,27-13*q,6-15*u+14*r,6)
  if k=='promo':
   st.cast('boy',(-.08,0,0),7,1,'sad',head=(18-29*q,-5+12*q,-9+7*q),voice=lip,look=(.18,-.78+1.49*q))
   st.camera((-.06,1.815,.26),2.687-.29*q,3-5*u,6-10*q,2-5*u,8)
  return
 if k=='hit':
  street(st,True,False);st.night=.29
  v=ease(u,.44,.605);r=wob(u,.6);p=ease(u,.04,.42);f=clip((u-.594)/.406)
  cyklop(st,(.57+3.918*f,-.12+5*f,-1.07-7*f),(-6-51*f,-6,11*f),.84,1,18,L=(3.31+3.35*f,3.027+f*6,3.631,1),R=(3.9,3.7,3.09,1))
  st.cast('boy',(-.902+.252*v,.019,.41),(0,66-16*p+22*v,7*p-11*v),1,'angry',(9,15),wave=(-51*p+153*v,-19),head=(-9,22-14*v,3))
  if u>.598:
   rubble(f,.12,1.54,.63,.79,27)
   for i in range(21):
    with group((.083,1.523,.868),(0,15,17.14*i)):
     box((0,.466+1.4*f,.011),(.047,.473+f*.364,.038),ogien if i%2 else '#fffbb6!',.017)
  st.camera((-.34+.394*v+.062*r,1.51+.33*f,.521),4.09-.33*p+.53*v,22-19*u,6-15*v,7-13*v+11*r,5)
  return
 if k=='gone':
  street(st,True,False)
  v=easeout(u,.01,.49)
  for j in (-1,1):
   for i in range(6):
    ball(((1.46+i*3+9.13*v)*j,10+1.09*cos(i)+.33*v,-13.6-.4*i),(5.38,1.994,3.02),'#ffeedd')
  if u<.66:
   for i in range(36):
    with group((0,6.54,-8.7),(0,0,10*i+19*v)):
     box((0,1.16+v*8,.327),(.109,.833+1.161*v,.117),'#fffae7!',.038)
  st.cast('boy',(0,0,0),161,1,'neutral',(13,10),wave=(7,96*(1-ease(u,.49,.93))),head=(-33+18*q,7,3))
  st.camera((0,4.041-1.812*ease(u,.47,.97),-2.74),11.621-3.539*u,11-16*u,-13+7*u,9-12*v,5)
  return
 street(st,True,False)
 if k in ['xp','block','ofcourse','name','stef']:
  v=1 if k in ('xp','block') else 0
  isxp=k=='xp';r=ease(u,.2,.77)
  if isxp:
   for i in range(35):
    a=2.4*i;h=(u+.27*i)%1
    ball((cos(a)*(.79+.768*h),.27+h*3.13,sin(a)*.783),(.047,.107,.041),'#ffde6d!' if i%2 else '#fff4af!')
  st.cast('boy',(0,0,0),10+9*r if not v else -7,1,'smile' if isxp else 'sad' if k in ('block','ofcourse') else 'neutral',(8+21*v,7+14*v),wave=(11+19*v,3+14*v),head=(-19+9*r if v else 5-9*r,12-9*r,-9+13*r),look=(.71-.62*v,.61*v),voice=lip)
  st.camera((-.013,1.718-.12*v,.125),3.426+1.024*v-.679*r-(.364 if k in ('ofcourse','stef') else 0),15-13*u if k!='stef' else -16+6*u,-7+11*q,-4+7*q,6)
 else:
  z=k=='which';l=k=='trainer'
  champ(st,(0,0,0),-19,1.032,'scared' if not z else 'shock',head=(-6+19*q,-11+16*w,4-9*q),voice=lip,arms=(13+33*q,13+(49 if l else 21)*q),wave=(21+58*q,16+54*q),look=(-.53,.39))
  st.camera((0,1.951,.177),3.422-.528*q-.173*l-.921*z,-29+16*u if l else -11+4*q,0+8*u,9-14*q,6)
