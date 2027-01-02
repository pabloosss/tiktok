"""Articulated six-part block actors for 'Najstraszniejszy chłopiec'.
Coordinate system: Y up, face towards +Z. Props use returned wrist points.
"""
from math import sin,cos,pi,radians,degrees,atan2,hypot,sqrt
from common import bracelet
from model import box,ball,cyl,cone,rod,group

_cast={
'boy':('#ffbf8d','#411d17','#80412c','#ffb309','#9e5107','#1b2857','#fff8fa'),
'pj':('#ffbf8d','#411d17','#80412c','#58bfff','#2959aa','#59a8f3','#2366a8'),
'bully':('#ffb780','#411e1c','#91462b','#1849b2','#ebf6ff','#172f53','#224782'),
'director':('#ffbe96','#42363e','#8b7378','#243553','#c42e4c','#263650','#492b31'),
'mom':('#ffc597','#711f27','#b1412b','#dd3764','#ffcb59','#61264e','#853251'),
'dad':('#f5ad7f','#563131','#804236','#258788','#74d0b1','#2c4965','#764937'),
'grandma':('#ffbc98','#aa9cae','#ebe4ea','#8753a8','#efc4ff','#472c67','#e46357'),
'dentist':('#ffcc9a','#342233','#553948','#f3ffff','#23b8b2','#1b7890','#185279')}
_ink='#130b14!'
_milk='#fffaf1'
_sides=(-1,1)

def _line(a,b,w,c):
    rod(a,b,w,c)
    for p in (a,b):ball(p,w*2,c)

def _strand(path,c):
    # Tapered locks curling away from the crown
    for a,b in zip(path,path[1:]):
        x,y,z=(b[i]-a[i] for i in range(3))
        d=sqrt(x*x+y*y+z*z)
        u=(a[3]-b[3])/d
        k=sqrt(max(0.,1-u*u))
        if k>.001:
            center=tuple((a[i]+b[i]+(b[i]-a[i])*u*(a[3]+b[3])/d)*.5 for i in range(3))
            cone(center,a[3]*k,b[3]*k,d*k*k,c,
                (degrees(atan2(z,hypot(x,y))),0,degrees(atan2(-x,y))))
        ball(a[:3],a[3]*2,c)

def _sweep():
    # Sides, nape, sculpted fringe, crown and cowlick
    dark='#381815'; base='#50231a'; mid='#652f20'; lite='#82422b'
    box((0,.097,-.135),(1.205,.964,.851),dark,.317)
    box((0,.357,-.004),(1.195,.552,.873),base,.261)
    for s in _sides:
        ball((.51*s,.142,.162),(.192,.697,.432),dark,(6,-4*s,-5*s))
        ball((.532*s,.205,.28),(.178,.65,.32),base,(4,-4*s,12*s))
        _strand([(.485*s,.218,.221,.112),(.566*s,.033,.215,.081),(.632*s,-.035,.166,.049),(.729*s,-.068,.123,.002)],base)
        _strand([(.508*s,.145,.081,.13),(.546*s,-.096,.037,.089),(.599*s,-.199,.015,.05),(.696*s,-.271,-.018,.001)],dark)
    _strand([(-.049,.521,.076,.181),(.213,.533,.182,.148),(.442,.43,.183,.098),(.64,.42,.125,.068),(.738,.502,.083,.001)],mid)
    _strand([(-.23,.46,.165,.211),(-.477,.368,.176,.143),(-.676,.363,.102,.069),(-.793,.442,.065,.001)],base)
    _strand([(-.12,.496,-.054,.129),(-.317,.637,-.083,.091),(-.498,.677,-.099,.054),(-.597,.782,-.131,.001)],base)
    _strand([(.036,.563,.082,.113),(.097,.726,.094,.069),(.068,.795,.096,.041),(-.066,.83,.086,.001)],mid)
    ball((-.165,.49,.221),(.969,.389,.476),base,(-2,1,18))
    ball((.27,.534,.28),(.561,.266,.346),mid,(8,0,-12))
    _strand([(.157,.456,.356,.114),(.352,.438,.388,.133),(.499,.341,.341,.106),(.607,.224,.286,.071),(.674,.055,.259,.001)],base)
    _strand([(.079,.511,.359,.099),(.262,.512,.398,.12),(.45,.423,.389,.092),(.593,.397,.328,.066),(.703,.476,.306,.001)],lite)
    _strand([(.094,.542,.284,.145),(-.124,.553,.349,.165),(-.315,.443,.361,.164),(-.503,.288,.313,.126),(-.668,.218,.272,.072),(-.818,.29,.23,.001)],mid)
    _strand([(.102,.466,.385,.121),(-.084,.473,.431,.117),(-.256,.39,.441,.106),(-.373,.255,.396,.092),(-.49,.117,.354,.065),(-.597,.075,.322,.001)],base)
    _strand([(.087,.456,.453,.062),(-.011,.456,.468,.084),(-.112,.417,.494,.075),(-.194,.362,.49,.055),(-.26,.285,.454,.001)],mid)

    _strand([(.109,.568,.438,.043),(-.061,.618,.453,.062),(-.199,.585,.472,.049),(-.353,.508,.47,.03),(-.476,.409,.424,.001)],lite)
    _strand([(.083,.471,.414,.038),(.186,.471,.477,.051),(.303,.401,.478,.049),(.383,.287,.46,.046),(.407,.115,.427,.001)],mid)
    _strand([(-.27,.383,.456,.026),(-.365,.29,.46,.026),(-.437,.19,.427,.023),(-.524,.134,.377,.001)],mid)

def _curve(x,y,z,w,dy,r,c,n=6):
    p=None
    for i in range(n+1):
        u=i*2/n-1
        q=(x+w*.5*u,y+dy*u*u,z)
        if p: rod(p,q,r,c)
        if i in (0,n):ball(q,(r*2,)*3,c)
        p=q

def _hair(k,h,hi):
    if k=='director':
        for s in _sides:
            ball((s*.519,.07,-.044),(.184,.537,.666),hi,(6,0,s*-7))
            ball((s*.46,.247,.119),(.225,.227,.427),h,(9,0,s*-12))
        ball((0,.027,-.33),(1.063,.592,.39),h)
        for i in range(3):
            ball((-.12+i*.044,.469,.071+i*.042),(.475,.062,.047),h,(0,-4,4))
        return
    if k in ('mom','grandma'):
        if k=='mom':
            box((.012,-.06,-.244),(1.306,1.187,.797),h,.37)
            for s in _sides:
                ball((s*.536,-.035,.059),(.295,1.073,.552),h,(4,2*s,6*s))
                ball((s*.563,-.337,.148),(.259,.528,.40),hi,(12,2*s,-23*s))
                ball((s*.503,.198,.28),(.154,.456,.26),hi,(2,0,15*s))
            ball((.17,.392,.301),(.851,.328,.408),h,(-10,6,-21))
            ball((.189,.407,.346),(.848,.281,.369),hi,(-13,10,-23))
            ball((-.382,.317,.243),(.562,.295,.355),hi,(2,-9,34))
            ball((.032,.529,.204),(.724,.207,.329),hi)
        else:
            ball((.026,.523,-.209),(.623,.514,.573),h)
            ball((-.008,.55,-.189),(.579,.51,.531),hi)
            cyl((0,.409,-.206),.316,.088,'#7e4588')
            for s in _sides:
                ball((s*.273,.356,.277),(.703,.35,.373),hi,(-6,0,-s*20))
                ball((s*.517,.144,.202),(.204,.416,.303),h)
                ball((s*.551,.15,.166),(.202,.459,.337),hi)
        box((0,.241,-.071),(1.217,.659,.898),h,.292)
        return
    # Sculpted cap and sideburns sit behind the forehead.
    box((0,.091,-.106),(1.191,.953,.852),h,.328)
    for s in _sides:
        ball((s*.507,.161,.161),(.164,.46,.437),h,(-8,-4*s,-5*s))
    if k=='bully':
        box((0,.389,.036),(1.105,.368,.9),h,.165)
        for i in range(6):
            ball((-.42+.16*i,.455-.012*i,.285),(.304,.362,.49),hi if i%2==0 else h,(25,0,-18))
        # A shaved stripe on the temple.
        for s in _sides:
            for j in range(2):
                box((s*.594,.094+.066*j,.004),(.014,.028,.206),'#f69d69',.006,(13,0,0))
    else:
        box((0,.324,.04),(1.117,.433,.862),h,.214)
        ball((-.165,.391,.331),(.863,.257,.352),hi,(4,-4,14))
        ball((-.077,.475,.238),(.881,.263,.401),h,(8,6,9))
        ball((.369,.355,.285),(.49,.241,.293),hi,(13,3,-27))
        if k=='dentist':
            box((0,.296,.025),(1.23,.131,.97),'#216e81',.056)
            cyl((0,.35,.528),.172,.092,'#40778a',(90,0,0))
            cyl((0,.35,.588),.14,.047,'#a4e7e9',(90,0,0))
            cyl((0,.35,.617),.11,.031,'#fffaaf!',(90,0,0))
            ball((-.041,.386,.632),(.081,.081,.017),'#ffffff!')

def _specs(s,grandma):
    a,b=(.202,.176) if grandma else (.213,.17)
    metal='#8b344a' if grandma else '#241e30'
    xyz=(s*.238,-.008 if grandma else -.011,.537)
    with group(xyz):
        for i in range(16):
            u,v=i*pi/8,(i+1)*pi/8
            rod((a*cos(u),b*sin(u),0),(a*cos(v),b*sin(v),0),.018,metal)
        ball((s*a,.02,.005),(.046,.048,.045),'#ffc576')
        rod((s*a,.02,0),(s*.356,.04,.064-.53),.019,metal)
        if s==1:rod((-a-.015,.017,0),(a-.452,.017,0),.024,metal)

def _wolf():
    shade='#42405b'
    fur='#69738c'
    silver='#d0d5df'
    box((0,.019,.507),(1.098,.731,.231),fur,.115)
    for s in _sides:
        # pointed ears and tufts
        cone((s*.401,.427,.483),.18,.023,.47,shade,(1,0,-s*18))
        cone((s*.405,.44,.557),.12,.01,.341,'#ffb0ac',(12,0,-s*18))
        cone((s*.532,-.039,.516),.164,.007,.353,fur,(0,0,-s*122))
        ball((s*.218,.06,.612),(.304,.199,.08),shade,(0,0,s*21))
        ball((s*.219,.055,.638),(.248,.141,.086),'#ffe64c',(0,0,s*21))
        ball((s*.208,.063,.676),(.057,.134,.03),_ink)
        ball((s*.216,.171,.634),(.397,.093,.092),_ink,(0,0,s*23))
        cone((s*.153,-.285,.669),.01,.066,.234,'#fffbdd')
        ball((s*.091,-.118,.645),(.333,.258,.212),silver)
        for j in range(2):
            ball((s*(.154+j*.051),-.149+j*.033,.741-j*.013),(.023,.026,.032),shade)
    ball((0,-.071,.747),(.208,.142,.133),_ink)
    ball((-.033,-.038,.802),(.067,.021,.017),'#a8b7c8')

def _star(x,y,z,r,c):
    for i in range(3):
        ball((x,y,z),(.68*r,2*r,.013),c,(0,0,60*i))


def _face(k,m,talk,blink,look):
    skin,h,hi,top,accent,pants,shoe=_cast[k]
    female=k in ('mom','grandma')
    boy=k in ('boy','pj')
    box((0,0,0),(1.055,1.005,.9),skin,.218)
    if boy:_sweep()
    else:_hair(k,h,hi)
    closed=m in ('sleep','laugh')
    blink=1. if closed else max(0,min(1,blink))
    happy=m in ('smile','smug','laugh')
    wide=m in ('shock','scared')
    browAngle={'angry':-26,'sad':24,'smile':4,'shock':13,'scared':24,'smug':-13,'sleep':9,'laugh':-3}.get(m,0)
    for s in _sides:
        if female:ball((s*.568,-.185,.29),(.082,.117,.082),'#fffbe6' if k=='grandma' else '#ffba2d')
        x=s*.166+look[0]*.036
        y=.018+look[1]*.031
        high=.184+(.029 if wide else 0)+(.046 if m=='smug' and s==1 else 0)-(.037 if m=='angry' else 0)
        tilt=8 if m=='smug' and s==1 else browAngle
        if k in ('director','grandma'):x=s*.233+look[0]*.022
        with group((s*(.226 if k in ('director','grandma') else .187),high,.452),(0,0,-s*tilt)):
            _curve(0,0,0,.191 if k!='bully' else .225,-.033 if m not in ('angry','smug') else -.009,.017 if female else .025 if k!='bully' else .039, '#351814!' if boy else h,5)
        if blink>.92:
            _curve(x,y,.455,.154,-.041 if m=='laugh' else .028,.017,_ink,4)
        else:
            squeeze=(1-blink)*(.68 if m in ('smug','angry') else 1)
            with group((x,y,.451),rot=(0,0,13*s if m=='angry' else 0),scale=(1,squeeze,1)):
                ball((0,0,.001),(.106 if wide else .093,.198 if wide else .181,.029),_ink)
                if female:
                    rod((s*.031,.058,.004),(s*.067,.083,.005),.014,_ink)
        if k in ('director','grandma'):_specs(s,k=='grandma')
    y=-.259 if k in ('director','dad') else -.221
    if k in ('director','dad'):
        for s in _sides:
            ball((s*.106,-.127,.461),(.272,.111,.098),h,(0,0,-s*(17 if k=='director' else 9)))
        if k=='dad':
            ball((0,-.469,.263),(.315,.131,.169),h,(28,0,0))
    if m=='sleep' and talk<.05:
        ball((0,y,.452),(.069,.048,.021),_ink)
    elif m in ('scared','shock','laugh') or talk>.09:
        openness=max(talk,.9 if m=='laugh' else .77 if wide else .05)
        height=.043+openness*.139
        width=.17 if wide else .313 if m=='laugh' else .251
        if m=='shock' or m=='scared':ball((0,y,.452),(width*.95,height+.032,.031),_ink)
        else:
            box((0,y,.455),(width,height,.032),_ink,min(.019,height*.43))
            if height>.08:
                ball((0,y-height*.286,.473),(width*.601,height*.354,.018),'#f96d7b')
            box((0,y+height*.31,.474),(width*.803,.031,.018),_milk,.008)
    else:
        y0=y-.042 if happy else y+.028
        shift=.079 if happy else -.057 if m in ('sad','angry') else 0
        with group((0,y0,.457),rot=(0,0,13 if m=='smug' else 0)):
            _curve(0,0,0,.307 if happy else .197,shift,.019,_ink)

def _clothes(k,top,accent,pants,shoe):
    width=.665 if k in ('dad','director','bully') else .601
    box((0,.963,0),(width,.766,.461),top,.019)
    if k=='boy':
        box((0,1.219,-.111),(.702,.368,.499),'#f38a12',.135)
        box((0,.612,0),(.607,.062,.46),'#ea8f09',.012)
        for s in _sides:
            _line((.147*s,1.339,.243),(0,1.236,.244),.012,accent)
            _line((.234*s,1.34,.24),(.06*s,1.19,.24),.012,accent)
            box((s*.158,1.278,.234),(.204,.054,.034),'#f89d03',.009,(0,0,s*36))
            box((.079*s,1.085,.261),(.026,.277,.033),_milk,.011,(0,0,4*s))
            box((.089*s,.963,.267),(.047,.062,.042),'#fff6ee',.008)
            _line((s*.215,.686,.233),(s*.215,.749,.233),.009,accent)
            _line((s*.215,.749,.233),(s*.161,.876,.233),.009,accent)
            _line((s*.161,.876,.233),(0,.876,.233),.009,accent)
            _line((s*.215,.686,.233),(0,.686,.233),.009,accent)
    elif k=='pj':
        box((0,1.265,.002),(.594,.082,.468),accent,.023)
        box((0,.637,.001),(.604,.064,.466),accent,.012)
        ball((.013,.968,.221),(.273,.267,.05),'#ffe768')
        ball((.074,1.01,.237),(.227,.231,.046),top)
        for x,y,z in ((.167,1.113,.228),(-.157,.799,.222),(.137,.784,.231),(.083,.979,.256),(-.17,1.086,.223)):
            _star(x,y,z,.043 if y>.8 else .031,'#ffed86')
    elif k in ('director','dentist','grandma'):
        box((0,1.077,.203),(.257,.417,.061),_milk if k!='dentist' else accent,.028)
        if k=='director':
            cone((0,1.032,.267),.067,.03,.35,accent)
            ball((0,1.194,.267),(.132,.12,.099),accent)
        if k=='grandma':
            for j in range(9):
                a=(j-4)*.355
                ball((.185*sin(a),1.216-.138*cos(a),.247),(.053,)*3,'#fffbe8')
        for s in _sides:
            box((s*.155,1.071,.219),(.123,.405,.071),
                '#416080' if k=='director' else accent if k=='grandma' else '#c1e3e5',.028,(0,0,-s*23))
        for j in range(2):
            cyl((0,.743+j*.106,.247),.029,.026,'#eeb442' if k!='dentist' else '#3a9ba8',(90,0,0))
        if k=='dentist':
            box((.155,.957,.265),(.154,.101,.027),'#3cb9c9',.013)
            for i in range(2):box((.155,.957,.28),(.071,.024,.01),'#fafafa',.004,(0,0,i*90))
    elif k=='bully':
        box((0,.966,.225),(.053,.619,.034),accent,.016)
        for j in range(4):ball((0,.77+j*.124,.246),(.034,.034,.021),top)
        box((0,.652,0),(.663,.115,.467),'#133067',.051)
        box((0,.653,0),(.67,.03,.476),accent,.014)
        for s in _sides:box((s*.18,.85,.222),(.136,.032,.039),accent,.014,(0,0,s*36))
        # a star patch
        cyl((.152,1.068,.235),.084,.025,'#133067',(90,0,0))
        _star(.153,1.067,.252,.069,'#ffdf66')
    elif k=='mom':
        box((0,.736,0),(.62,.304,.477),pants,.026)
        box((0,.883,0),(.625,.082,.483),'#662740',.009)
        box((0,.89,.243),(.124,.087,.032),accent,.015)
        for s in _sides:
            rod((s*.183,1.244,.197),(0,1.023,.272),.011,accent)
        ball((0,.988,.27),(.089,.107,.041),accent)
    elif k=='dad':
        for s in _sides:
            box((s*.118,1.194,.196),(.182,.155,.078),accent,.027,(0,0,-s*28))
        box((0,.921,.229),(.045,.488,.018),accent,.009)
        for j in range(3):ball((0,1.083-.147*j,.244),(.031,)*3,_milk)
        box((.168,.998,.222),(.158,.148,.041),accent,.02)

def person(kind,t,mood='smile',talk=0,blink=0,look=(0,0),head=(0,0,0),arms=(0,0),wave=(0,0),stride=0,mask=False):
    k=kind
    skin,h,hi,top,accent,pants,shoe=_cast[k]
    phase=t*3+len(kind)
    breath=.009*sin(phase)+.027*abs(stride)
    hands=[]
    width=.391 if k in ('dad','bully','director') else .355
    for s in _sides:
        angle=25*stride*s
        with group((s*(width*.5+.003),.754+breath*.4,0),(angle,0,s*(3.4+1.9*abs(stride)))):
            box((0,-.308,0),(width-.006,.631,.368),pants,.016)
            box((0,-.661,.012),(width-.004,.121,.4),shoe,.016)
            box((0,-.726,.012),(width-.003,.053,.404),_milk,.012)
            if k=='pj':
                _star(-.026*s,-.22+.05*s,.191,.043,'#ffe891')
                ball((.046*s,-.241-.055*s,.19),(.033,.033,.011),'#ddeeff')
                _star(.061*s,-.457+.035*s,.19,.037,'#ffe891')
            else:
                for i in range(2):
                    box((0,-.626-i*.051,.213),(.148,.018,.014),'#a599ae' if k=='boy' else _milk,.006)
    with group((0,breath,0)):
        with group((0,.175,0),scale=(1.174,1,.794)):
            _clothes(k,top,accent,pants,shoe)
        for i,s in enumerate(_sides):
            a=s*(arms[i]+2+sin(phase+i)*1.25)
            f=wave[i]+stride*21*s
            if head[0] < -68:
                a=176*s
                f=58+2*sin(phase+i*2)
            x=s*(width+.166+.104*max(0,(arms[i]-115)/55)-.113*(sin(radians(wave[i]))**2))
            if head[0] < -68:x=s*.477
            shoulder=(x,1.349+(.118 if head[0] < -68 else 0),0)
            with group(shoulder,(-f,0,a)):
                armfabric=accent if k=='bully' else top
                box((0,-.125,0),(.351,.591,.36),armfabric,.018)
                if k!='boy':
                    cuff=top if k=='bully' else (accent if k!='director' else _milk)
                    box((0,-.377,0),(.354,.082,.364),cuff,.009)
                if k=='pj':_star(0,-.162,.184,.047,'#ffe494')
                if k=='bully':box((0,-.39,.002),(.355,.029,.366),'#ffce46',.005)
                if k=='bully' and i==1:
                    with group((0,-.423,0)):bracelet()
                box((0,-.507,0),(.345,.193,.355),skin,.017)
            a,f=radians(a),radians(f)
            # Grip plane, lifted clear of the block hand while carrying clues.
            lift=.151 if k in ('pj','bully') else .004
            hands.append((x+.516*sin(a)*cos(f),shoulder[1]+breath-.516*cos(a)*cos(f)+lift,.516*sin(f)+.043))
        cyl((0,1.53,0),.149,.207,skin)
        with group((0,1.857+.003*sin(phase),.025),head,(.663,.658,.724)):
            _face(k,mood,talk,blink,look)
            if mask:_wolf()
    return tuple(hands)
