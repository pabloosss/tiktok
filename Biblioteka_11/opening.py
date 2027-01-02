"""Telefon, rekwizyty i kolory postaci."""
from stage import *
import actors_r6 as ac
from sets3 import _disc,_star,_room,_rug,_plant
SIL="#bde7ff";W="#fff7e6";RED="#ff1935!"
GOLD='#ffbb26';MINT='#54ffe6!';NAVY='#102956';BLACK='#171829';LILAC='#a849ff!';PINK='#ff4881!'
def recol(start,palette):
 colors={rgb(a):rgb(b) for a,b in palette.items()}
 for j in range(start,len(items)):
  v=items[j]
  if v[5:9] in colors:items[j]=(*v[:5],*colors[v[5:9]],*v[9:])

def ring(cx,cy,cz,r,w,c,n=22):
 for i in range(n):
  a=2*pi*i/n;b=2*pi*(i+1)/n
  rod((cx+r*cos(a),cy+r*sin(a),cz),(cx+r*cos(b),cy+r*sin(b),cz),w,c)

def phone(power=True):
 box((0,0,0),(.324,.55,.084),'#0c112d',.043)
 box((0,0,-.04),(.31,.53,.031),'#83caff',.026)
 box((0,0,.042),(.286,.493,.018),'#4635a4!' if power else '#131c38',.011)
 for i in range(2):
  _disc(-.089+i*.072,.182,-.056,.031,BLACK,.012)
  _disc(-.089+i*.072,.182,-.063,.017,'#224780',.008)
 box((0,.241,.055),(.11,.024,.009),BLACK,.005)
 if power:
  _disc(0,.077,.055,.086,'#7668ea!',.012)
  _disc(0,.103,.069,.032,W+'!',.01)
  ball((0,.039,.069),(.103,.051,.012),W+'!')
  for a in [-1,1]:
   _disc(a*.069,-.143,.056,.043,'#28ef87!' if a==-1 else RED,.008)
   box((a*.069,-.14,.067),(.045,.013,.012),W,.005,(0,0,-19 if a==-1 else 0))
   for j in [-1,1]:box((a*.069+j*.019,-.149,.068),(.011,.011,.011),W,.004)
def rich(st,pos=(0,0,0),rot=0,s=1,m='smile',head=(0,0,0),arms=(0,0),wave=(0,0),walk=0,voice=0,look=(0,0)):
 start=len(items)
 if isinstance(rot,(float,int)):rot=(0,rot,0)
 with group(pos,rot,s):
  hands=ac.person('director',st.t,m,voice,blink(st.t),look,head,arms,wave,walk)
  end=next(i for i in range(start,len(items)) if items[i][1:4]==(1.055,1.005,.9))
  del items[end:]
  recol(start,{'#243553':NAVY,'#c42e4c':'#ea2334','#263650':'#21233d','#492b31':BLACK})
  box((.253,1.179,.197),(.186,.064,.03),SIL,.011,(0,0,13))
  box((.253,1.144,.209),(.203,.051,.041),NAVY,.009)
  _star(-.162,1.284,.227,.058,GOLD)
  with group((0,1.857+.011*sin(3*st.t+8)+.027*abs(walk),.025),head,(.663,.658,.724)):
   start=len(items)
   ac._face('dad',m,voice,blink(st.t),look)
   recol(start,{'#563131':'#171523','#804236':'#302b3c'})
   for i in range(4):
    ball((-.273+.163*i,.562-.023*i,.016),(.251,.229,.764),BLACK,(16,0,11))
  return tuple(point(h) for h in hands)
def lounge(st):
 _room('#ffd2a6','#bf7157','#ffb868',True)
 _rug(.021,.791,4.244,3.376,'#ffd3ab','#ee6b6b','#ffb086')
 for i in range(-10,11):box((.521*i,2.4,-2.962),(.081,4.8,.048),'#ffbd91')
 box((0,2.411,-2.93),(3.924,2.589,.137),W,.056)
 box((0,2.411,-2.845),(3.71,2.427,.078),'#7260b0!',.029)
 _disc(-.836,2.862,-2.781,.449,'#ffecaf!',.038)
 for j in range(-6,7):
  h=.497+.615*cos(j*71)**2
  x=j*.272
  box((x,1.247+h*.5,-2.744),(.262,h,.037),'#43447c!')
  for i in range(int(h/.206)):
   box((x+.05*sin(i),1.447+i*.197,-2.715),(.063,.107,.027),'#ffbf6f!' if i%2 else '#969fe5!')
 for x in [-.537,.537]:box((x,2.42,-2.722),(.101,2.42,.156),W)
 for side in [-1,1]:
  for i in range(5):box((side*(1.558+.155*i),2.174,-2.569+sin(i)*.111),(.216,3.427,.213),'#ec6173' if i%2 else '#ce425c',.098,(0,0,side*(3.681+.33*sin(st.t*4))))
  _plant(side*2.626,.016,-.881,1.431)
  box((side*1.656,.756,-.144),(.437,1.278,1.606),'#285a87',.108)
  box((side*1.656,1.339,-.148),(.446,.18,1.621),'#53abc7',.083)
  box((side*.735,.622,-.129),(1.474,.355,1.408),'#42a8be',.109)
  with group((side*1.169,1.214,-.283),(-8,side*-22,side*9)):
   box((0,0,0),(.669,.739,.289),'#ffad38',.117)
   _star(0,0,.143,.219,'#fff093')
 box((0,.937,-.737),(3.276,1.626,.411),'#388fa9',.151,(-6,0,0))
 box((0,.293,-.119),(3.291,.474,1.364),'#276089',.103)
 rod((-2.263,3.798,-2.571),(2.263,3.798,-2.571),.041,GOLD)
