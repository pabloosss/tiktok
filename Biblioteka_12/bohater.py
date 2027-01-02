"""Mistrz świata w szafirowej zbroi i koronie."""
from stage import *
import actors_r6 as ac
def champ(st,pos=(0,0,0),rot=0,s=1,m='shock',**kw):
 if isinstance(rot,(int,float)):rot=(0,rot,0)
 t=st.t; step=kw.get('walk',0); br=.009*sin(t*3+5)+.027*abs(step)
 h=kw.get('head',(0,0,0))
 gold='#f5b54e';lite='#fff1ad';dk='#21243d';az='#12688b';gem='#8cf9ff!'
 with group(pos,rot,s):
  ix=len(items)
  hands=st.cast('bully',m=m,**kw)
  cols={rgb(a):rgb(b) for a,b in (('#1849b2',az),('#ebf6ff','#23304c'),('#172f53',dk),('#224782','#253051'),('#411e1c','#442125'),('#91462b','#663132'))}
  for j,part in enumerate(items[ix:],ix):
   a=part[5:9]
   if a in cols:items[j]=(*part[:5],*cols[a],*part[9:])
  with group((0,br,0)):
   for side in (-1,1):
    for j in range(3):
     box((side*.197,1.42-.142*j,.227),(.429,.143,.092),[gold,'#206093','#224171'][j],.019,(0,0,side*27))
    for j in range(2):
     box((side*(.587+j*.042),1.53-.102*j,0),(.483,.126,.508),[gold,'#354064'][j],.04,(0,0,-13*side))
    cyl((side*.645,1.529,.256),.047,.028,lite,(90,0,0))
   box((0,1.208,.296),(.247,.247,.081),dk,.021,(0,0,45))
   box((0,1.209,.337),(.2,.2,.04),gold,.019,(0,0,45))
   box((0,1.21,.356),(.117,.117,.05),gem,.018,(0,0,45))
   box((0,.909,.224),(.739,.136,.092),dk,.017)
   box((0,.903,.265),(.225,.151,.072),gold,.013)
   with group((0,1.501,-.208),(11+4*sin(5*t),0,0)):
    box((0,-.631,-.06),(1.095,1.247,.065),'#8f213a',.023)
    for j in (-1,1):box((j*.522,-.641,-.033),(.038,1.233,.039),gold)
   with group((0,1.857+.003*sin(5*t+1),.025),(h[0]+1.6*sin(4*(t+pos[0]*.37)),h[1]+1.7*cos(2*t),h[2]+2.4*sin(2.6*t))):
    cyl((0,.355,0),.489,.098,gold)
    cyl((0,.317,0),.497,.031,lite)
    for j in range(10):
     with group(rot=(0,36*j,0)):
      cone((0,.486,.438),.14,.005,.285 if j%2==0 else .19,gold,(8,0,0))
      if not j%2:ball((0,.646,.46),.055,lite)
      ball((0,.371,.48),(.087,.096,.041),gem)
 return hands
