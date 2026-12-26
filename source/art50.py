s=open('art40.py').read(); i=s.index('\n@r\ndef gor'); exec(s[:i].replace("import sys",'import sys'))
s=open('art40.py').read(); a=s.index('def thin('); b=s.index('@r',a); exec(s[a:b])
def clean(q,th=118,z=None):
    mn=q.min(2); bgm=cv2.medianBlur(mn,15); m=((mn.astype(int)-bgm>28)).astype('uint8')
    if z is not None: m=m*z
    return cv2.inpaint(q,cv2.dilate(m,np.ones((5,5))),5,cv2.INPAINT_TELEA)
@r
def arw():
    two('Armored Warrior',mp('ec371g',[[(262,88),(275,78),(292,80),(302,70),(303,88),(316,87),(305,98),(304,110),(292,112),(290,126),(280,122),(268,114),(248,106),(262,102)],[(262,112),(284,122),(234,216),(212,206)]],cutb=(110,50,330,425),t=18),dark((75,85,95),(12,12,18),560,350,520,79),500,515,500,l=(20,205,1.35,1.1))
@r
def hel(): two('Mystic Great Helm',mp('ec371g',[[(752,219),(766,208),(778,184),(792,176),(824,170),(852,176),(872,192),(872,208),(862,226),(872,262),(878,310),(868,336),(800,346),(752,348),(750,334),(766,306),(764,262),(766,236)],[(852,140),(862,138),(874,160),(873,190),(862,186),(864,166)]],h=9),dark((80,70,150),(12,10,26),480,400,480,71),500,400,430,l=(40,215,1.25,.9),halo=(150,150,240),rim=.6)
@r
def bow(): two('Warrior Bow',thin('ec371g',(36,540,388,800),[([(62,770),(82,752),(150,658),(185,628),(225,606),(300,592),(345,575),(364,560)],26)],[],88,24),dark((110,70,45),(18,12,12),500,375,540,73),500,385,860,l=(46,215,1.3,1.2),halo=(200,160,80),rim=.6)
@r
def sto(): two('Sealed Sword Stone',poly('ec371g',[(740,548),(923,524),(924,816),(740,794)],h=10),dark((90,110,120),(12,14,22),500,360,500,91),500,385,440,l=(40,215,1.2,1.0),halo=(120,220,220),rim=.6)
@r
def mkn(): two('Master Knight',cut('n1muda',(80,70,360,405),24),bg('p646dx',(29,460,552,898),.75,.35,1.3,bl=7,m=.55),440,520,640,l=(26,210,1.3,1.25))
@r
def kab():
    two('Kabasaur',mp('n1muda',[[(806,112),(880,104),(906,118),(904,200),(916,240),(860,255),(806,232),(806,190)],[(778,115),(805,108),(808,180),(780,180)],[(888,104),(930,130),(934,205),(905,210)]],cutb=(755,12,950,415),t=22),bg('m01iii',(81,59,438,354),.7,.5,1.2,lo=35,hi=225,g=1.15,sat=1.35,bl=5,m=.6),500,570,480,l=(26,215,1.3,1.1),halo=(80,130,170))
@r
def dsp(): two('Dark Spirits',cut('n1muda',(120,500,335,868),24),dark((70,60,130),(10,8,22),500,375,540,93),500,375,355,l=(28,215,1.25,1.2),halo=(130,120,230),rim=.6)
@r
def amo(): two('Amon',cut('cig3nf',(700,490,925,855),16),dark((130,110,60),(20,14,12),420,300,520,95),540,570,530,l=(18,190,1.4,1.25),halo=(220,190,110),rim=.5)
def sp(n,k,b,cx=.5,cy=.5,z=1,h=14,lo=52,hi=235,sat=1.2,g=1.1,boost=None):
    q=box(k,b); im=lv(cov(den(q,h,3),cx,cy,z),lo,hi,g,sat)
    if boost: x,y,r,c,s=boost; im=glow(im,x,y,r,c,s)
    fin(im,n)
@r
def jud(): sp('Judgement','n1muda',(632,492,1100,872),.5,.6,1.5)
@r
def cle(): sp('Storming Ray','fxkemc',(24,38,498,418),.5,.55,1.6,boost=(500,375,300,(60,110,200),.35))
@r
def hor(): sp('Frozen Hornet','hhkid0',(622,40,1094,420),.48,.78,1.9)
@r
def que(): sp('Queen Eyes','hhkid0',(28,496,502,872),.49,.62,1.5,boost=(500,400,380,(140,20,10),.3))
@r
def dua(): sp('Dual Poison','hhkid0',(634,498,1106,878),.5,.85,1.9,boost=(500,400,360,(20,110,20),.3))
@r
def qua(): sp('Quartet Slayer','fxkemc',(632,44,1108,424),.5,.6,1.35,h=9)
@r
def exp(): sp('Explosive','hhkid0',(28,40,502,422),.5,.5,1.7,boost=(500,370,360,(200,70,0),.35))
@r
def cor(): sp('Corrosive Elements','fxkemc',(28,500,502,882),.5,.52,1.7,boost=(500,370,340,(110,150,0),.35))
@r
def sea(): scene('Sealed Magic','t3cyzn',(172,90,600,411+50),.5,.6,1.0,lo=20,hi=235,g=1.05,sat=1.15,h=4)
@r
def one(): scene('One Night of Ruin','t3cyzn',(724,96,1206,500),.5,.5,1.0,lo=20,hi=190,g=1.2,sat=1.3,h=4)
@r
def dcl(): scene('King Edwards Realm','s9n41o',(152,195,600,530),.5,.5,1.0,lo=18,hi=215,g=1.1,sat=1.2,h=4)
@r
def wor():
    q=clean(box('e2xgn9',(52,672,262,829)),z=(np.mgrid[0:157,0:210][0]<90).astype('uint8')); im=lv(cov(den(cv2.GaussianBlur(q,(0,0),.8),10,4),.5,.5,1.0),25,215,1.15,1.1); fin(im,'Worship Domain')
@r
def gat():
    q=clean(clean(box('e2xgn9',(672,86,1076,342)).copy())); fin(lv(cov(den(q,10,3),.3,.5,1.0),24,205,1.2,1.2),'Gate of the Dead')
@r
def bur():
    q=clean(box('eqp6zp',(8,126,466,416)).copy()); fin(lv(cov(den(q,12,3),.45,.5,1.05),24,175,1.25,1.15),'Buried Townsfolk')
@r
def cav():
    im=G('vc8ho8')[145:780,160:1005].astype('float32'); r=im.mean((1,2)); env=cv2.GaussianBlur(cv2.dilate(r.reshape(-1,1),np.ones((13,1))),(1,41),sigmaX=1,sigmaY=6).ravel()
    im=im*(env/np.maximum(r,1)).clip(1,2.2)[:,None,None]; im=cv2.sepFilter2D(im,-1,np.float32([.2,.6,.2]),cv2.getGaussianKernel(9,2.2).astype('float32')); im=cv2.fastNlMeansDenoisingColored(np.clip(im,0,255).astype('uint8'),None,5,5,5,15)
    q=lv(cov(im,.4,.4,1.05),10,140,1.35,1.15); fin(glow(q,270,215,190,(190,140,50),.45),'Caved-In Passage',sh=1.0)
@r
def lin():
    q=G('xal6w3').copy(); m=np.zeros(q.shape[:2],'uint8'); m[118:520,0:28]=(cv2.GaussianBlur(q,(0,0),1).min(2)[118:520,0:28]>75); q=cv2.inpaint(q,cv2.dilate(m,np.ones((7,7))),7,cv2.INPAINT_TELEA)
    im=lv(cov(q,.5,.5,1.0),14,205,1.05,1.35); im=glow(im,720,340,260,(30,70,150),.35); im=glow(im,110,540,190,(30,70,150),.35); fin(im,'Lingering Shadow of Evil')
import traceback
N=['Armored Warrior','Mystic Great Helm','Warrior Bow','Sealed Sword Stone','Master Knight','Kabasaur','Dark Spirits','Amon','Judgement','Storming Ray','Frozen Hornet','Queen Eyes','Dual Poison','Quartet Slayer','Explosive','Corrosive Elements','Sealed Magic','One Night of Ruin','King Edwards Realm','Worship Domain','Gate of the Dead','Buried Townsfolk','Caved-In Passage']
for k,f in R.items():
    if len(sys.argv)<2 or k in sys.argv[1:]:
        try: f()
        except Exception: print(k,traceback.format_exc()[-300:])
T=[cv2.resize(cv2.imread(f'art/{n}.png'),(400,300),interpolation=cv2.INTER_AREA) for n in N]; T+=[np.zeros((300,400,3),'uint8')]*(25-len(T))
cv2.imwrite('t50.png',np.vstack([np.hstack(T[i:i+5]) for i in range(0,25,5)]))
