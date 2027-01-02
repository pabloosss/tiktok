"""Animacja postaci i obsługa kamery."""
from render3 import *
from actors_r6 import person
from town_r6 import town
from sets3 import set3
FPS=30
def clip(a):return min(1.,max(0.,a))
def ease(t,a=0,b=1):
    f=clip((t-a)/(b-a));return f*f*(3-2*f)
def swing(t,a,b):return sin(pi*clip((t-a)/(b-a)))
def easeout(t,a,b):return 1-(1-clip((t-a)/(b-a)))**3
def wob(t,a):return exp(-max(0,t-a)*8)*sin(24*max(0,t-a))
def talk(t):return .55+.32*sin(t*24)+.13*sin(t*41)
def blink(t):return max(0,1-abs((t+1.24)%3.23-1.6)*11)
def slipper():
    box((0,0,0),(.29,.084,.52),'#7E3161',.04)
    box((0,.042,0),(.295,.06,.52),'#FBAA90',.028)
    ball((0,.09,.078),(.30,.192,.343),'#EC5792')
    for s in (-1,1):
        ball((.05*s,.169,.145),(.044,.045,.045),'#44224D')
        ball((.082*s,.208,.032),(.063,.172,.074),'#FFC6BD',(-41,0,-12*s))
    ball((0,.153,.187),(.045,.037,.034),'#fff4d4')
def cash():
    for i in range(4):
        box((0,i*.029,0),(.52,.026,.29),'#b2ea98' if i%2 else '#4c986c',.008,(0,i*3-5,0))
    box((0,.047,0),(.15,.128,.31),'#FECA46',.015)
    for i in range(3):cyl((.157,.13+.04*i,.038),.08,.04,'#ffb631' if i%2 else '#ffde6e')
def bag():
    box((0,.32,0),(.23,.20,.10),'#273660',.044)
    box((0,0,0),(.63,.77,.39),'#2061AA',.149)
    box((0,.13,.06),(.62,.44,.352),'#4598DB',.118)
    box((0,-.157,.187),(.494,.274,.14),'#ff903b',.061)
    for i in [-1,1]:box((.162*i,.111,.237),(.073,.321,.058),'#f8e882',.017)
    cyl((0,.141,.239),.079,.036,'#ffe93f',(90,0,0))
def drill():
    rod((0,.035,0),(0,.52,0),.052,'#3f7e9f')
    cyl((0,.339,0),.057,.267,'#bbd5e0')
    ball((0,.544,0),(.151,.182,.139),'#ddebee')
    rod((0,.546,0),(-.172,.546,0),.026,'#637683')
    ball((-.18,.546,0),(.067,.067,.067),'#b2d8e6')
def webcam():
    box((0,0,0),(.54,.363,.27),'#fcf3dd',.09)
    box((0,.006,.107),(.485,.3,.135),'#25305b',.065)
    for i,(r,c) in enumerate([(.147,'#56658b'),(.122,'#19172D'),(.091,'#3455a1'),(.057,'#151430')]):
        cyl((0,0,.17+.021*i),r,.049,c,(90,0,0))
    ball((-.036,.034,.246),(.049,.05,.019),'#baf8ff!')
    ball((.188,.087,.176),(.041,.041,.046),'#FE274D!')
def clues(s):
    if s==0:
        for i in range(-4,5):
            ball((i*.029,.128-.016*abs(i),.047*cos(i*5)),(.123,.22+.04*cos(i*3),.12),['#279FDA','#67DEFA','#1bc5df'][i%3],(0,0,-10*i))
    else:
        cone((0,.072,0),.149,.113,.144,'#FFAD55')
        cone((0,.177,0),.115,.08,.066,'#FFE9B3')
        cone((.019,.265,0),.081,.012,.141,'#FFBA70',(0,0,-17))
class Stage:
    def __init__(self,t,w=360,lip=.0):
        self.t=t;self.w=w;self.env=None;self.tags=[];self.night=0;self.extra={};self.paint=[];self.lip=lip
    def location(self,k,night=0):
        self.env=k;self.night=night;town(self.t) if k=="city" else set3(k,self.t)
    def camera(self,at,distance,yaw=0,pitch=0,roll=0,dof=13,focus=None):
        a,b=radians(yaw),radians(pitch)
        self.at=at
        self.cam=tuple(at[i]+distance*j for i,j in enumerate((sin(a)*cos(b),sin(b),cos(a)*cos(b))))
        self.roll=roll;self.dof=7 if self.env=='city' else dof;self.focus=focus if focus else distance-min(.36,distance*.15)
    def tag(self,n,at,born=0,scale=1,highlight=False):
        if n!=None and self.t>=born:self.tags.append((n,point(at),born,scale,highlight))
    def cast(self,k,pos=(0,0,0),rot=0,s=1,m='smile',arms=(0,0),head=(0,0,0),look=(0,0),walk=0,wave=(0,0),n=None,born=0,voice=0,mask=False,prop=None,tagscale=1):
        t=self.t;p=t+pos[0]*.37
        if type(rot) in [int,float]:rot=(0,rot,0)
        with group(pos,rot,s):
            hs=person(k,p,m,voice,blink(p),look,(head[0]+1.6*sin(4*p),head[1]+1.7*cos(2*p),head[2]+2.4*sin(2.6*p)),arms,wave,walk,mask)
            if prop:
                for hand,item,ang,size in prop:
                    with group(hs[hand],ang,size):item()
            self.tag(n,(0,2.57 if k=='grandma' else 2.5,0),born,tagscale)
            return tuple(point(h) for h in hs)
    def screen(self,pt):
        def unit(v):return v/np.linalg.norm(v)
        d=unit(np.subtract(self.at,self.cam));r=unit(np.cross(d,(0,1,0)));u=np.cross(r,d)
        v=np.subtract(pt,self.cam);k=1280*.5/(tan(radians(27))*max(.1,v@d))
        a=radians(self.roll);return (360+k*(v@r*cos(a)+v@u*sin(a)),640+k*(v@r*sin(a)-v@u*cos(a)))
    def show(self):
        return render(self.cam,self.at,self.w,roll=self.roll,night=self.night,dof=self.dof,focus=self.focus)
