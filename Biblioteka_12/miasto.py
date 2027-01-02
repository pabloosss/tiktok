"""Kacper • dach akademii, trening i urząd. Samodzielne modele, animacje i kamery."""
from stage import *
from sets3 import _room, _disc, _books, _clock, _star, _plant
from common import wood,sword,shield
from town_r6 import _tree, _lamp
import actors_r6 as ac

ink='#162339'; edge='#273f55'; chrome='#8495a5'; ice='#daeee8';sand='#e9cf9d'
gold='#d99639';sun='#ffc257!';light='#9ce1ea!';pale='#fff3c9!';warn='#ff4736!'
sides=(-1,1)

def _swap(begin,mapping):
    pairs={rgb(c):rgb(d) for c,d in mapping.items()}
    for n in range(begin,len(items)):
        row=items[n]
        if row[5:9] in pairs:items[n]=(*row[:5],*pairs[row[5:9]],*row[9:])

def _paw(x,y,z,r,c):
    with group((x,y,z),scale=r):
        for s in sides:
            ball((s*.19,-.25,0),(.71,.81,.19),c,(0,0,s*42))
            for q in (0,1):
                ball((s*(.22+.393*q),.43-.26*q,0),(.34,.498,.14),c,(0,0,-s*(14+18*q)))

def _tower(x,y,z,j):
    col=('#3d5267','#5c7890','#486373')[j%3]; glass=('#476985','#588299','#34556d')[j%3]
    box((x,y-9,z),(2.81,18,3),col)
    box((x,y-.05,z),(2.88,.17,3.2),'#93a8af')
    box((x-.3,y+.292,z),(1.6,.6,1.5),'#778899')
    for s in sides:
        box((x+1.24*s,y-9,z+1.51),(.155,18,.21),'#819cb0')
    h=10+(j%4)
    for r in range(h):
        c=(glass if (j+r)%7 else '#ffcb82!')
        box((x,y-.638-r*.869,z+1.514),(2.22,.415,.04),c)
        if r<6:box((x,y-.638-r*.869,z+1.535),(.104,.47,.02),col)
    if j%3==1:
        cyl((x,y+1.18,z),.053,1.92,ink)
        ball((x,y+2.146,z),.128,warn)

@lru_cache(2)
def _academy():
    idx=len(items)
    for j in range(3):
        box((0,35-14*j,-29),(140,14.01,.22),('#6a9aba!','#7cacca!','#a2c2d0!')[j])
    for j in range(-7,8):
        d=-16.6+cos(j*18)*3.25
        _tower(3.21*j,4.23+3.36*cos(j*22+1.2)+1.08*(j%3),d,j)
    for s in sides:
        for j in range(5):_tower(s*(12.42+1.92*cos(j)),5.58+3.92*cos(j*5.82),-7+3.5*j,j)
    box((0,-.51,0),(15.1,.59,15.1),edge)
    for j in range(-5,6):
        for a in range(-5,6):
            if a*a+j*j<5:continue
            box((a*1.35,-.248,j*1.35),(1.331,.074,1.334),'#657483' if (a+j)%2 else '#637080')
    for r,y,h,c in [(4,-.199,.186,ink),(3.885,-.116,.046,gold),(3.79,-.08,.14,edge),
                    (3.41,-.007,.014,chrome),(3.39,-.006,.012,ink),(3.29,-.003,.009,light),
                    (3.24,.0,.01,edge),(2.59,.004,.013,'#42566b'),(2.42,.006,.013,'#475e74'),
                    (1.21,.009,.012,'#8ba0ac'),(1.195,.012,.011,'#405368')]:
        cyl((0,y,0),r,h,c)
    for i in range(36):
        with group(rot=(0,i*10,0)):
            box((0,.012,3.074),(.045,.018,.12+.186*(i%3==0)),sun if i%3==0 else chrome)
            if not i%9:
                for s in sides:box((s*.13,.012,2.799),(.32,.021,.051),gold,.004,(0,s*37,0))
    for j in [0,90,-90]:
        with group(rot=(0,j,0)):
            for i in range(-7,8):
                box((i,.202,-6.611),(.097,.867,.123),edge,.013)
            for i in range(3):box((0,.058+.29*i,-6.611),(14.03,.043 if i<2 else .098,.12),chrome if i<2 else sand)
            box((0,-.183,-6.62),(14.2,.133,.252),ink)
    for s in sides:
        for z in (-4.2,0,4.2):
            x=s*(4.17 if z<0 else 5.38)
            with group((x,-.21,z),(0,21 if z<0 else -90*s,0)):
                box((0,1.2,0),(.52,2.41,.7),ink,.045)
                for i in range(3):
                    box((0,1.81*i+.246,0),(.72,.221,.873),edge,.032)
                    box((0,1.81*i+.351,0),(.72,.052,.848),gold,.023)
                box((0,3.31,0),(.441,2.44,.55),edge,.031)
                box((0,3.34,.283),(.13,1.89,.041),light,.018)
                box((0,4.63,0),(.52,.22,.71),ink)
                box((0,4.772,0),(.467,.056,.61),pale)
                for i in range(3):box((0,1.165+.248*i,.361),(.313,.112,.049),chrome,.016)
                if z<0:
                    with group((-s*.89,3.1,-.037)):
                        rod((-.96,1.56,0),(.96,1.56,0),.044,gold)
                        box((0,0,0),(1.1,3.03,.07),'#70343a')
                        for a in sides:
                            box((a*.49,0,.043),(.022,3.0,.019),gold)
                            box((a*.254,-1.558,.03),(.635,.51,.041),'#70343a',0,(0,0,a*39))
                            box((a*.153,.339,.067),(.129,.712,.051),sand,0,(0,0,-26*a))
                        _star(0,.29,.12,.143,sun)
    v=tuple(items[idx:]);del items[idx:];return v

def _roof(st):
    items.extend(_academy())
    st.night=.24
    for j in range(3):
        x=(st.t*(1+j*.41)+j*10)%30-15
        with group((x,4.387+.79*j+.28*cos(st.t+j),-10.086-.15*j)):
            box((0,0,0),(1.51,.343,.412),edge,.123)
            box((0,.124,.062),(.928,.256,.362),ice,.122)
            ball((-.702,0,0),(.458,.147,.31),light)

def _spark(pos,t,r=.16,c=sun):
    with group(pos,(0,0,t*58)):
        for i in range(2):
            ball((0,0,0),(.214*r,r,.208*r),c,(0,0,i*90))

def slime(t,pos=(0,0,0),jump=0,s=1,yaw=0):
    q=.057*cos(t*7)+.27*jump
    with group(pos,(0,yaw,0),((1-q)*s,s*(1+q),(1-q)*s)):
        body='#83b748'
        ball((0,.218,0),(.725,.481,.611),body)
        ball((0,.298,0),(.561,.427,.528),body)
        for i in range(5):
            a=i*2*pi/5+sin(t*3)*.131
            ball((.245*cos(a),.101,.243*sin(a)),(.278,.178,.225),body)
        for a in sides:
            ball((.109*a,.282,.294),(.048,.094,.035),'#183026!')
            ball((.153*a,.227,.268),(.082,.045,.053),'#d7c480')
        ball((0,.229,.306),(.083,.039,.037),'#183026!')
        ball((-.12,.392,.189),(.108,.065,.046),'#deff9c!',(0,0,23))
        ball((-.046,.42,.193),.026,'#deff9c!')

def bunny(t,pos=(0,0,0),jump=0,s=1,yaw=0):
    fur='#ede4d9'; nose='#d88a7f'
    with group(pos,(0,yaw,0),s):
        ball((0,.288,-.306),.191,ice)
        ball((0,.248,-.054),(.451,.466,.598),fur)
        for a in sides:
            ball((.137*a,.092,.183),(.164,.126,.245),fur,(23*jump,0,0))
            ball((.184*a,.101,-.173),(.178,.206,.244),fur,(-51*jump,0,0))
        with group((0,.401+.04*jump,.14),(7*jump,3.7*sin(t*4),8*cos(t*4))):
            ball((0,.028,0),(.523,.415,.442),fur)
            for a in sides:
                with group((.104*a,.135,0),(-18-38*jump+8*a,0,-a*(14+9*sin(t*7+a)))):
                    ball((0,.226,0),(.154,.548,.123),fur)
                    ball((0,.23,.041),(.093,.417,.047),nose)
                ball((.13*a,.046,.183),(.047,.073,.047),'#27181d!')
                ball((.122*a,.064,.207),.013,ice)
                ball((.048*a,-.026,.202),(.116,.113,.083),ice)
            ball((0,-.005,.235),(.069,.052,.048),nose)

def _sparks(st,y,s=1):
    for i in range(21):
        a=i*2.7
        r=(.62+.184*sin(i*7))*s
        b=((i*3.0127+st.t*(.76+.08*sin(i)))%1)
        _spark((r*cos(a),y+1.42*b,r*sin(a)),st.t+i,.106*sin(pi*b),sun if i%2 else pale)

CIVIL='intro choices extreme hood sure stop first blob bunny warning teleport years gears wood stats bug recall office clerk petname answer race breed size tall vax idk room look roof yell'.split()

def _armor(st,k,x,z,yaw,scale,u):
    with group((x,.016,z),(0,yaw,0),scale):
        side=-1 if k=='bully' else 1
        g=sin(st.t*4.38+side)
        arm=21+14*g
        dex=46-12*g
        c='#215075' if side<0 else '#834366'
        hands=st.cast(k,m='smug' if side<0 else 'smile',head=(-6+2*g,-10*side+5*g,-4*g),arms=(arm,15) if side<0 else (7,arm),wave=(dex,0) if side<0 else (0,dex))
        hand=hands[0 if side<0 else 1]
        with group(tuple(np.linalg.solve(__import__('model').mat,(*hand,1)))[:3],(12,0,-side*14-9*g),1.32 if side<0 else .87):
            if side<0:sword()
            else:shield()
        box((0,1.159,.134),(.74,.508,.29),c,.039)
        box((0,1.169,.277),(.646,.36,.076),gold,.033)
        box((0,1.178,.301),(.588,.321,.061),c,.03)
        for a in sides:
            for j in range(3):
                box((a*(.551-.039*j),1.353+.084*j,0),(.435-j*.059,.138,.502),gold if j==0 else c,.051,(0,0,-a*13))
            box((.253*a,1.06,.324),(.306,.065,.037),sand,.022,(0,0,a*35))
            box((a*.207,.414,.198),(.339,.381,.13),c,.041)
            box((a*.207,.591,.206),(.358,.062,.14),gold,.012)
        for j in range(2):box((0,.843+j*.08,.191),(.693,.067,.088),gold if j else c,.012)
        _star(0,1.184,.361,.129,sun,4)
        with group((0,2.284,.034),(0,0,-5*g)):
            cyl((0,0,0),.48,.126,gold)
            for i in range(8):
                with group(rot=(0,45*i,0)):
                    cone((0,.102,.434),.094,.008,.227,gold)
                    ball((0,.206,.434),.052,light)
    _sparks(st,.23)

def _training(st,k,u):
    t=st.t; e=easeout(u,.05,.79); q=ease(u,.071,.781)
    _roof(st)
    if k=='intro':
        p=-1.52+1.6*easeout(u,.05,.732)
        st.cast('boy',(0,.016,p),-8+16*q,.942,'smug' if u>.6 else 'smile',(7,10+112*ease(u,.52,.86)),(-17+21*e,12-16*q,3-7*e),(.16,.3),sin(10*t)*(1-ease(u,.4,.7)),(5,16*e),voice=st.lip)
        for s,w in zip(sides,['bully','mom']):
            st.cast(w,(s*1.23,.017,p-.984-.36*q),-s*13,.902,'smile',(5,12),head=(0,-s*12,5*s),walk=sin(t*8+s)*(1-q))
        for i in range(6):
            with group((0,.121,-3.01),(0,0,i*60+t*41)):
                box((0,3.54,0),(.918,.081,.082),sun,.03)
        st.camera((0,1.446+.149*e,p),5.862-3.024*e-.193*u,-21+28*q,16-21*e,6-8*q,9)
    elif k in ('choices','extreme'):
        fast=k=='extreme';v=(u*3.32)%1 if not fast else u
        pulse=swing(v,.079,.53);p=ease(u,.03,.77)
        eye=1-2*p
        st.cast('pj',(0,.01,0),16-24*q if not fast else -5,.91,'smug' if fast else 'smile',
           (6,3+19*pulse),head=(-13+9*pulse,eye*17 if not fast else 5,7*eye),look=(eye,.82),wave=(8,42+52*pulse+37*int(fast)),voice=st.lip)
        if fast:_sparks(st,.393)
        st.camera((0,1.642+.047*q,0),3.49-.349*e-.38*int(fast),14-23*q if not fast else -10+19*q,-4+7*q,3-6*q,8)
    elif k=='hood':
        a=ease(u,.02,.797);v=swing(u,.176,.928)
        st.cast('boy',(0,.014+.265*v,0),-19+36*a,.96,'smug' if u<.42 else 'laugh',(11+57*e,14+51*e),
            head=(32-38*e,-9+14*e,6-14*e),look=(.22,-.58),voice=st.lip)
        _sparks(st,.62)
        st.camera((0,1.095+.714*a,0),1.465+1.28*a,-8+19*u,-2+5*a,7-10*e,6,focus=1.177+1.282*a)
    elif k in ('sure','stop'):
        stop=k=='stop'; a=ease(u,.071,.673)
        pulse=swing((u*6)%1,0,1) if not stop else swing(u,.17,.48)
        b=swing(u,.246,.883) if stop else 0
        st.cast('boy',(0,.016+.103*b,0),-16+21*e,.94,'angry' if stop or u>.549 else 'sad',
            (8+120*b,17+98*b),(-14+14*pulse,18-21*e,7-11*e),(.13,.96),wave=(9,55+56*pulse),voice=st.lip)
        st.camera((0,1.722+.079*e,0),3.20-.25*e-.18*b,6-19*e+16*a,-3+7*e,3*sin(t*4)+7*b,9)
    elif k=='first':
        st.cast('boy',(0,.016,-.11+.183*e),16-38*q,.925,'smile' if u<.33 else 'angry',(17+33*e,16+18*e),head=(-6+7*q,-12+26*q,-6+11*q),
                wave=(9,5+59*e),prop=[(1,wood,(9,0,-109+124*e),.87)],voice=st.lip)
        st.camera((.134,1.58-.218*e,0),2.52+1.555*e,23-35*q,1-7*e,-9+13*e,7)
    elif k in ('blob','bunny','recall'):
        if k=='recall':
            which=u>.5
            v=(u*2)%1
        else:which=k=='bunny';v=u
        bounce=swing(v,.119,.841)
        st.cast('mom' if which else 'bully',(-.253,.017,-.30),28,.919,'laugh' if v>.483 else 'smile',(12,5+32*bounce),head=(19+8*bounce,4-14*bounce,6-16*bounce),look=(.45,-1),wave=(8,41*bounce))
        with group((.373,.017,.273),(0,-6,0),1.324):
            (bunny if which else slime)(t,(.018,.04+.271*bounce,.19*v),bounce,1,-29+22*v)
        st.camera((.109+.144*v,1.13-.355*ease(v,.031,.89),.061),3.788-1.071*easeout(v,.03,.953),21-27*v,15-17*v,-5+10*v,5,focus=3.485-1.11*easeout(v,.03,.953))
    elif k=='warning':
        st.night=.24+.37*e
        st.cast('boy',(0,.018,0),-4,.93,'shock' if u>.489 else 'smile',(10-8*e,13-10*e),head=(-21*e,8-13*e,-4+9*e),look=(0,1),voice=st.lip)
        st.camera((0,1.662,0),3.786-1.777*e,16-24*e,10-16*e,-4+10*e,9)
    elif k=='teleport':
        p=ease(u,.079,.812);y=10*ease(u,.681,1)
        st.night=.33+.538*p
        st.cast('boy',(0,.013+y,0),23-51*e,.928,'scared',(9+53*p,7+78*p),head=(26*sin(2*pi*u),-26+42*q,7-15*q),look=(.47,sin(3*pi*u)),wave=(46*p,15),voice=st.lip)
        for i in range(31):
            a=2*pi*i/31+t*.73; r=.922+.16*sin(a*7)
            x=r*cos(a);z=r*sin(a)
            if z>.32 and abs(x)<.67 and u<.68:continue
            f=(u*2+.779*i)%1
            color=warn if i%4 else pale
            box((x,.06+p*f*4.30,z),(.032,.16+.52*p,.032),color,.016)
            if i%2==0:box((1.12*x,.008+p*f*2.39,1.12*z),(.052,.052,.059),color,.01,(0,t*185,i*54))
        for i in range(2):
            for j in range(31):
                with group(rot=(0,j*360/31+(1-2*i)*t*102,0)):
                    box((0,.03+.065*i,1.06+i*.176),(.187,.048,.077),warn if j%4 else pale,.008)
        st.camera((0,1.562-.291*e+.749*p,0),3.187+1.616*e+1.157*p,-13+39*p,11+25*e-54*p,4-19*q,5)
    elif k=='years':
        for j,w in enumerate(('boy','bully','mom')):
            st.cast(w,((j-1)*1.44,.021,-1.26+1.59*e),11-22*e,1-.6*(1-e),head=(12-18*q,4-13*q,4),walk=sin(t*9+j))
        st.camera((0,1.654,0),8.74-4.412*e,23-34*e,32-39*e,8-15*e,7)
    elif k=='gears':
        _armor(st,'bully',-.731,-.06,13,1.019,u)
        _armor(st,'mom',.749,-.071,-15,1,u)
        st.camera((-.762+1.495*q,1.428+.312*e,0),4.413-.774*e+.19*u,-14+27*q,2-8*e,-6+11*e,5)
    elif k=='wood':
        st.cast('boy',(0,.018,0),-7,1.,'sad' if u<.83 else 'smug',(13,3+19*e),head=(17*e,21*e,-13*q),look=(.76,-.43),wave=(3,14+52*e),prop=[(1,wood,(0,0,-84+73*e+4*sin(11*t)),.791)],voice=st.lip)
        st.camera((.093+q*.17,1.558-.121*e,0),4.24-1.394*e,12+9*e,11+3*e,4-11*e,6)
    elif k in ('stats','bug'):
        b=k=='bug'
        st.cast('boy',(-.204,.017,0),14,1,'sad' if not b else 'shock' if u<.36 else 'neutral',(7,19-14*q),head=(-13-2*e,18-11*e,-8+33*q if b else 2),look=(.47,1),wave=(5,94-33*e if b else 46+48*e),voice=st.lip)
        st.camera((-.034,1.851,0),3.457-.317*e-.364*int(b),13-17*e,-2+6*q,3-6*e,9)
    else:raise KeyError(k)

def civil(st,k,u):
    if k in CIVIL[:17]:_training(st,k,u)
    else:_office(st,k,u)

def _frontdesk():
    box((0,.456,0),(6,.903,1.077),'#617673',.027)
    for i in range(-14,15):
        box((i*.203,.455,.543),(.147,.825,.088),'#315252',.013)
    box((0,.929,0),(6.1,.145,1.229),'#b58360',.033)
    box((0,.813,.561),(6.1,.088,.068),'#e9c398',.012)
    with group((.599,1.004,-.055),(0,14,0)):
        box((0,.045,0),(.38,.083,.237),ink,.027)
        box((0,.227,0),(.126,.294,.13),edge,.014)
        with group((0,.528,0),(-8,0,0)):
            box((0,0,0),(.954,.636,.101),ink,.044)
            box((0,0,.052),(.837,.536,.078),edge,.029)
            box((0,0,-.061),(.882,.571,.016),'#739c9c!',.007)
            box((.289,.143,.098),(.153,.136,.017),sun,.004,(0,0,7))
            _paw(0,.024,.1,.104,ice)
            for i in range(13):
                box((.49-.028*i-.208,-.201,.094),(.013,.055,.021),ink)
            ball((.383,-.244,.103),.029,light)
    with group((-.192,1.001,-.417),(0,7,0)):
        box((0,.022,0),(1.137,.059,.275),ink,.012)
        for j in range(3):
            for i in range(14):box((.52-.08*i,.059,.073-.075*j),(.072,.027,.063),chrome,.007)
    for i in range(4):
        with group((-1.357,1.049+.103*i,-.028),(0,7*i,0)):
            box((0,0,0),(.613,.103,.773),'#7a4a39' if i%2 else '#365d75',.012)
            box((0,0,.015),(.598,.088,.774),'#faf2d2',.01)
            box((-.08,.054,0),(.22,.017,.32),ice,.004)
    with group((-1.039,1.0,.38)):
        box((0,.071,0),(.44,.143,.127),gold,.009)
        box((0,.071,.058),(.413,.111,.032),ink,.004)
        _paw(-.113,.071,.082,.054,sand)
        for j in range(7):box((-.025+.028*j,.07,.084),(.018,.056 if j%3 else .039,.012),sand)
    with group((1.274,.999,.16)):
        cyl((0,.147,0),.129,.292,sand)
        cyl((0,.291,0),.109,.011,ink)
        for j in range(5):
            with group((.049*sin(j*5),.129,.033*cos(j)),(14*sin(j*13),0,17*cos(j*4))):
                cyl((0,.207,0),.016,.428,(warn,gold,ice,edge,chrome)[j])

@lru_cache(2)
def _reception(reverse=False):
    idx=len(items)
    for s in sides:
        with group((0,0,-3.996*s),(0,0 if s==1 else 180,0)):
            box((0,2.4,-.127),(11,4.89,.25),'#e1d3b6')
            box((0,.518,0),(11,1.07,.077),'#43625e')
            box((0,1.086,.034),(11,.099,.094),'#a27652')
            box((0,3.8,.065),(11,.115,.144),'#c4b498')
            if s==1:
                _clock(-1.322,2.649,.125,.441,'#994b34',ice,15,12)
                for i in range(-1,2):
                    with group((.71+1.037*i,2.257,.087)):
                        box((0,0,0),(.86,1.219,.071),'#b48751',.021)
                        box((0,0,.047),(.778,1.129,.027),ice,.006)
                        _paw(0,.225,.08,.219,'#40887d')
                        for j in range(5):
                            box((0,-.069-j*.083,.069),(.556 if j%2==1 else .451,.03,.021),'#597070')
                for i in range(2):
                    with group((-3.31+5.982*i,0,.427)):
                        box((0,1.337,0),(1.54,2.68,.707),'#5f4539')
                        for j in range(4):
                            box((0,.373+.618*j,.124),(1.409,.61,.654),'#8c6146')
                            _books(-.552,.441+.614*j,.34,(edge,'#7c3d35',sand,chrome,'#20584e',sand,'#81392c'))
                        _plant(0,2.703,.062,.741)
            else:
                for i in range(-2,3):
                    x=i*1.905
                    box((x,2.383,.094),(1.89,2.381,.171),ice,.029)
                    box((x,2.383,.194),(1.722,2.238,.066),'#97b0bd')
                    for j in range(3):
                        box((x+.41-.381*j,2.509,.239),(.212,1.981,.015),'#acc4ca',0,(0,0,-16))
                    for j in range(5):box((x,3.481-j*.138,.314),(1.741,.123,.066),'#869ea1',.018,(13,0,0))
                    box((x,.412,.559),(1.765,.164,.803),'#467279',.055)
                    for a in sides:box((x+a*.627,.202,.539),(.062,.414,.071),chrome)
                    box((x,.734,.244),(1.786,.639,.153),'#336169',.055,(7,0,0))
        box((s*5.5,2.27,0),(.178,4.587,8.05),'#d0bc93')
        _plant(s*3.438,.012,1.251,1.03)
    box((0,4.21,0),(11,.094,8.3),'#aead99')
    box((0,-.051,0),(11,.1,8.05),'#789595')
    for i in range(-5,6):
        for j in range(-4,5):box((i,.004,j),(.98,.013,.98),'#899a97' if (i+j)%2 else '#a6b0a7')
    if not reverse:_frontdesk()
    if reverse:
        _plant(2.521,.014,3.24,2.15)
    v=tuple(items[idx:]);del items[idx:];return v

def _official(st,u,key):
    t=st.t
    idx=len(items)
    pointit=easeout(u,.237,.655) if key=='room' else 0
    tap=.147+.807*sin(t*16)
    a=key in ('petname','race','size','vax','room')
    st.cast('grandma',(-.218,.014,-.88),4,1.014,'neutral',(7+94*pointit,6),head=(13-5*pointit+2*tap,17-14*pointit,3-7*pointit),look=(.71,-.86),
            wave=(47+4*tap-45*pointit,48-6*tap),voice=st.lip if a else 0)
    _swap(idx,{'#8753a8':'#315062','#efc4ff':'#83b9aa','#aa9cae':'#634744','#ebe4ea':'#9f775a','#e46357':'#66483c','#7e4588':'#303a3e','#8b344a':'#553b31'})
    with group((-.008,1.187,-.654),(0,9,0)):
        box((0,0,0),(.231,.109,.032),ice,.007)
        box((.029,0,.019),(.082,.045,.009),edge)
        _paw(-.067,0,.023,.049,'#437467')

def _clinic_roof(t,a):
    box((0,0,0),(12.48,.327,5.13),'#4d5366')
    box((0,.179,0),(12.62,.159,5.26),'#c2af8c')
    box((0,.312,0),(12.37,.235,5.01),'#71625b')
    for i in range(-4,5):
        box((i*1.37,.171,2.577),(1.341,.477,.14),'#426c69')
        box((i*1.37,.415,2.629),(1.38,.096,.077),sand)
    _paw(0,.168,2.661,.269,ice)
    for i in range(2):
        x=3.951-1.6*i
        box((x,.728,.146),(1.413,.63,1.541),edge,.044)
        box((x,1.049,.119),(1.525,.134,1.583),chrome,.026)
        for j in range(5):box((x,.518+.11*j,.957),(1.194,.047,.049),chrome)
    with group((-3.91,.411,-.141),(0,0,-13*a)):
        cyl((0,.732,0),.168,1.476,chrome)
        cyl((0,1.371,0),.26,.152,edge)
        box((0,1.44,0),(.687,.123,.612),chrome)
    for j in range(14):
        b=(j*31.124+1.18*t)%1
        box((4.601*sin(j*21),-.251-a*(3.92*b+.37),-1.913+3.99*(.5+.49*cos(j))),(.14,.28,.186),chrome if j%3 else '#a2906b',.012,(t*183,j*3,t*216))

def _building():
    box((0,21,-40),(170,100,.42),"#8ea6be!")
    box((0,-.306,0),(65,.623,61),'#546776')
    box((0,4.628,0),(11.77,9.25,4.623),'#b2a581')
    for j in range(3):
        h=1.521+j*3.09
        box((0,h+1.297,2.377),(11.978,.245,.238),'#365452')
        for i in range(-3,4):
            x=i*1.594
            if j==0 and i==0:continue
            box((x,h,2.356),(1.319,1.761,.112),'#d5e0d7')
            box((x,h,2.448),(1.171,1.646,.117),'#32506a')
            box((x-.3,h,2.512),(.058,1.652,.064),'#abc4ce')
            box((x,h+.35,2.52),(1.189,.048,.077),ice)
            box((x,h-.866,2.532),(1.49,.117,.423),sand)
    box((0,1.238,2.515),(1.666,2.471,.172),'#315360')
    box((0,2.598,2.939),(2.715,.28,1.512),'#427b72')
    _paw(0,2.979,3.725,.46,ice)
    for j in range(-3,4):
        _tower(6.371*j,6.792+4*cos(j*4.97),-18.622,j)
    for s in sides:
        _plant(s*5.511,.01,4.243,2.163)
        _lamp(s*2.83,6.448,1.831)

def _lift(st,u):
    from stefan import stefan
    st.night=.24
    q=ease(u,.172,.869);b=wob(u,.30);c=swing(u,.094,.657)
    _building()
    hands=stefan(st,(0,0,-5.385),0,1.248,'up',q*.58)
    x,y,z=tuple((a+b)*.5 for a,b in zip(hands[0],hands[2]))
    with group((x,y+.025-.146*(1-q),z+1.845),(-2.2-6*q,6*q,-3*q-2*b)):
        _clinic_roof(st.t,q)
    st.camera((0,8.481+.095*c+2.21*q,-2.671*ease(u,.71,1)),25.373-1.383*easeout(u,.02,.317)+1.474*q-10.54*ease(u,.719,1),29-11*q-11*ease(u,.725,1),13+6*q-3*c,-7*q+3.5*b,2,focus=22)

def _office(st,k,u):
    t=st.t; q=ease(u,.083,.884);e=easeout(u,.093,.847)
    if k=='roof':
        _lift(st,u);return
    rev=k in ('answer','breed','tall','idk','look','yell','office')
    items.extend(_reception(rev))
    if not rev:_official(st,u,k)
    step=easeout(u,.014,.936) if k=='office' else 1
    look=k in ('look','yell')
    turn=1 if k=='yell' else ease(u,.13,.717) if look else 0
    yell=k=='yell'
    shift=.21*sin(t*8) if yell else 0
    yaw=174+44*turn
    if rev:
     with group((.018-.036*q,.026+shift*.157,1.236+1.74*(1-step)),(0,yaw,0)):
        st.cast('boy',m='angry' if yell else 'shock' if look and turn>.51 else 'sad' if k=='idk' else 'neutral' if k!='office' else 'smile',
            arms=(14+97*turn+shift*42,8+38*turn-27*shift) if k!='idk' else (7+56*q,7+56*q),head=(-2-27*turn+9*shift,9+14*turn,-6+11*q+13*shift),look=(.34,turn),
            walk=sin(t*9)*(1-step) if k=='office' else 0,wave=(36+49*turn+shift*20,13+17*q),voice=st.lip if rev and k not in ('look','office') else 0)
    if k=='office':
        st.camera((.033,1.47,1.31+1.59*(1-step)),4.202-1.31*e,128+41*e,21-16*q,6-10*q,7)
    elif not rev:
        a=k in ('clerk','room')
        camera={'petname':-9,'race':2,'vax':7,'size':-4,'room':6,'clerk':9}[k]
        st.camera((-.227-.22*(k=='room')*e,1.602+.125*q,-.76),(3.68-.717*e if a else 2.37-.27*e)+.67*(k=='room'),camera-10*q,13-7*e,-2+5*q,7)
    else:
        z={'answer':2.694,'breed':2.477,'tall':3.276,'idk':3.343,'look':2.679,'yell':3.503}[k]
        ang=193+5*q+24*turn if look else 177+7*q
        st.camera((0,1.686+.147*turn,1.324),z-.389*e-.66*int(yell)*q,ang,4-8*turn,-3+6*q+11*shift,6)
