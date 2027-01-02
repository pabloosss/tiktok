"""Sceny Kuby i jego brata na Ziemi."""
from stage import *
from bank import rich
from opening import recol, phone, lounge
from sets3 import _room,_clock,_rug,_plant,_books,_city,_disc,_star
from rules import link
import actors_r6 as ac

earthkeys='city heavencall answer talk huh car save road wake listen cry bro'.split()
def _head(t,x,head,walk=0):
 p=t+x*.37
 return group((0,1.857+.012*sin(3*p+3)+.027*abs(walk),.025),(head[0]+1.6*sin(4*p),head[1]+1.7*cos(2*p),head[2]+2.4*sin(2.6*p)),(.663,.658,.724))

def brother(st,pos=(0,0,0),rot=0,s=1,m='smile',head=(0,0,0),arms=(0,0),wave=(0,0),walk=0,voice=0,look=(0,0)):
 if isinstance(rot,(float,int)):rot=(0,rot,0)
 start=len(items)
 s=s*1.06
 hs=st.cast('boy',pos,rot,s,m,arms=arms,head=head,wave=wave,walk=walk,voice=voice,look=look)
 recol(start,{'#ffb309':'#ec233d','#9e5107':'#9e1120','#1b2857':'#204c8b','#f38a12':'#c1192c','#ea8f09':'#ad0c30','#f89d03':'#fd4c4a','#381815':'#101326','#50231a':'#171829','#652f20':'#25263b','#82422b':'#303656','#351814!':'#141226!'})
 with group(pos,rot,s),_head(st.t,pos[0],head,walk),group((.312,-.155,.454),(0,9,16)):
  box((0,0,0),(.214,.083,.026),'#fff7dd!',.012)
  box((0,0,.014),(.074,.071,.009),'#efd5ba')
  for j in [-1,1]:
   for i in [-1,1]:ball((.073*j,.016*i,.013),.013,'#af805c')
 return hs

NAVY='#132043';PEACH='#ffbf8d';SKY='#79dcff!';CORAL='#f64d50';WHITE='#fff9e6';TEAL='#1998ab';PINK='#ff626d!';GOLD='#ffbb26';BERRY='#621d39';TURQ='#25eadb!'
def _picture(st,p):
 with group(p,(-7,17,0),.78):
  box((0,.395,-.011),(.967,.811,.054),'#b25d35',.024)
  box((0,.395,.026),(.937,.781,.022),GOLD,.011)
  box((0,.395,.042),(.867,.711,.024),WHITE,.01)
  box((0,.399,.062),(.812,.661,.024),'#5fbcf5!',.009)
  _disc(-.302,.634,.085,.067,'#ffec83!',.01)
  for s in (-1,1):
   ball((s*.222,.179,.093),(.361,.193,.025),'#5aa04d')
  with group((0,.098,.093),scale=(.267,.267,.043)):
   v=Stage(.17,st.w)
   brother(v,(-.645,0,0),10,.924,'smile',head=(1,3,-7),arms=(146,1),wave=(9,14))
   v.cast('boy',(.591,.004,.605),-11,.862,'laugh',head=(0,-4,7),arms=(1,92),wave=(44,9))
def _incoming(st):
 phone(True)
 box((0,.029,.048),(.263,.228,.029),'#6145c9!',.012)
 box((0,-.076,.071),(.118,.014,.013),'#97efff!',.002)
 _disc(0,.044,.08,.079,'#806fff!',.016)
 for s in (-1,1):
  for j in range(3):ball((s*(.047+.012*j),.023+.015*j,.093),(.064-.003*j,.016,.009),'#fffdf4!',(0,0,23*s))
 _disc(0,.048,.095,.041,'#ffe7c0!',.013)
 with group((0,.104,.104),(-66,0,0)):
  from opening import ring
  ring(0,0,0,.048,.007,'#ffdf17!',18)
def _sedan(st,x,z,u,driver=True):
 from opening import ring
 c='#163d7a';top='#245397';rim='#84a1bc';o='#0b172d';cream='#e1ecf5'
 with group((x,-.097+.014*sin(25*u),z),(.61*sin(u*15),0,1.13*sin(12*u)),.92):
  box((0,.588,0),(2.558,.774,4.302),c,.119)
  box((0,.982,1.471),(2.442,.218,1.325),top,.077)
  box((0,1.175,-1.782),(2.414,.69,.113),o,.032)
  box((0,1.876,-1.773),(2.216,.901,.095),'#34617b',.027)
  box((0,2.364,-.506),(2.487,.143,2.749),top,.058)
  box((0,.765,2.168),(1.028,.476,.066),o,.046)
  box((0,.359,2.163),(2.492,.176,.106),NAVY,.044)
  box((0,.359,-2.163),(2.51,.176,.106),NAVY,.044)
  for j in (-1,1):
   box((0,.446,2.222*j),(.593,.145,.041),cream,.012)
   for i in range(-2,3):box((.098*i,.446,2.244*j),(.056,.076,.008),NAVY)
  for j in range(-4,5):box((j*.105,.777,2.206),(.034,.362,.024),rim)
  for s in [-1,1]:
   box((s*1.14,1.621,.776),(.154,1.427,.161),c,.027,(-16,0,0))
   box((s*1.141,1.631,-1.639),(.181,1.483,.166),c,.031,(13,0,0))
   box((s*1.203,1.132,-.421),(.13,.455,2.815),top,.043)
   box((s*1.173,1.822,-.52),(.109,1.088,.164),o,.026)
   box((s*.631,1.308,-.599),(.986,1.455,.259),o,.095)
   box((s*.631,1.927,-.598),(.712,.428,.413),NAVY,.087)
   box((s*.886,.819,2.146),(.581,.253,.107),'#fffa8b!',.029)
   box((s*.875,.761,-2.144),(.608,.261,.105),'#ee262d!',.039)
   box((s*.786,.782,-2.197),(.263,.093,.027),'#ffbe61!',.023)
   box((s*1.326,1.416,.718),(.363,.16,.28),c,.064)
   for j in [-1,1]:
    box((s*1.293,1.079,-.435+.697*j),(.042,.083,.32),rim,.017)
    with group((s*1.218,.426,j*1.345),(0,0,90)):
     cyl((0,0,0),.425,.253,o)
     cyl((0,-s*.134,0),.283,.048,rim)
     for b in range(3):box((0,-s*.153,0),(.082,.045,.541),NAVY,.011,(0,u*1640+60*b,0))
  if driver:
   start=len(items)
   rich(st,(.545,.025,-.03),m='shock' if u>.36 else 'smug',head=(7-11*u,-2+6*u,-3),arms=(0,0),wave=(74,74))
   del items[start:start+10]
   ring(.549,1.233,.579,.363,.045,o)
   for i in range(3):rod((.549,1.233,.579),(.549+.363*cos(i*2.094),1.233+.363*sin(i*2.094),.579),.031,rim)
