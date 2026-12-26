import cv2,numpy as np,glob
B='/tmp/claude-tool-results/6f3e3083-5ba8-5fd8-af51-360cc72e89e7/'
def G(k): return cv2.imread(glob.glob(B+'*-%s-*.jpg'%k)[0])
W,H=1000,750
def den(im,h=7,up=2):
    im=cv2.resize(im,None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC)
    return cv2.fastNlMeansDenoisingColored(cv2.GaussianBlur(im,(0,0),1.1),None,h,h+3,5,17)
def cov(im,cx=.5,cy=.5,z=1):
    h,w=im.shape[:2]; s=min(w/W,h/H)/z; cw,ch=W*s,H*s; x=min(max(cx*w-cw/2,0),w-cw); y=min(max(cy*h-ch/2,0),h-ch)
    return cv2.resize(im[int(y):int(y+ch),int(x):int(x+cw)],(W,H),interpolation=cv2.INTER_LANCZOS4)
def lv(im,lo=20,hi=245,g=1.,sat=1.):
    f=np.clip((im.astype('float32')-lo)/(hi-lo),0,1)**(1/g); m=cv2.GaussianBlur(f.mean(2),(0,0),1.5)[...,None]; k=np.clip((m-.06)/.22,0,1); f=f.mean(2,keepdims=True)*(1-k)+f*k; sm=cv2.bilateralFilter(f.astype('float32'),9,.12,6); f=sm*(1-k)+f*k; f=np.where(m<.2,cv2.GaussianBlur(f.astype('float32'),(0,0),3)*(1-k)+f*k,f); m=f.mean(2,keepdims=True); return (np.clip(m+(f-m)*sat,0,1)*255).astype('uint8')
rng=np.random.default_rng(3); GR=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('float32'),(0,0),.9)
yy,xx=np.mgrid[0:H,0:W].astype('float32'); V=np.clip(1-((xx/W-.5)**2+(yy/H-.5)**2)*.85,0,1)[...,None]
def fin(im,n,v=1,sh=.7,g=5):
    f=im.astype('float32'); f=f+(f-cv2.GaussianBlur(f,(0,0),2.4))*sh; f=f*(V if v else 1)+GR[...,None]*g
    cv2.imwrite(f'art/{n}.png',np.clip(f,0,255).astype('uint8'))
def box(k,b): a=G(k); return a[b[1]:b[3],b[0]:b[2]]
def scene(n,k,b,cx=.5,cy=.5,z=1,lo=30,hi=240,g=1.1,sat=1.1,h=7): fin(lv(cov(den(box(k,b),h),cx,cy,z),lo,hi,g,sat),n)
def cut(k,b,t=34,up=3,it=5):
    im=den(box(k,b),6,up); bg=np.median(im.reshape(-1,3),0); d=np.abs(im.astype('float32')-bg).max(2); m=np.full(d.shape,cv2.GC_PR_BGD,'uint8'); m[d>t]=cv2.GC_PR_FGD; m[d>t*2.2]=cv2.GC_FGD; m[d<t*.35]=cv2.GC_BGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); a=((m==1)|(m==3)).astype('uint8')
    n,l,s,_=cv2.connectedComponentsWithStats(a); keep=[i for i in range(1,n) if s[i,4]>s[1:,4].max()*.05]; a=np.isin(l,keep).astype('float32')
    a=cv2.GaussianBlur(a,(0,0),1.4); ys,xs=np.where(a>.3); sl=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; return im[sl],a[sl]
def put(bg,o,a,cx,cy,w,rot=0,sh=(18,26,22,.6),tint=(1,1,1)):
    s=w/o.shape[1]; M=cv2.getRotationMatrix2D((o.shape[1]/2,o.shape[0]/2),rot,s); M[:,2]+=(cx-o.shape[1]/2,cy-o.shape[0]/2)
    O=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC).astype('float32')*np.array(tint[::-1],'float32'); A=cv2.warpAffine(a,M,(W,H))
    dx,dy,bl,st=sh; S=cv2.GaussianBlur(cv2.warpAffine(A,np.float32([[1,0,dx],[0,1,dy]]),(W,H)),(0,0),bl)*st
    b=bg.astype('float32')*(1-S[...,None]); return np.clip(b*(1-A[...,None])+O*A[...,None],0,255).astype('uint8'),A
def glow(im,x,y,r,c,s): return np.clip(im+np.exp(-(((xx-x)**2+(yy-y)**2)/r**2))[...,None]*np.array(c[::-1],'float32')*s,0,255).astype('uint8')
scene('Human World','boakjy',(10,8,524,436),.5,.55,1.0,g=1.15)
scene('Earth World','boakjy',(626,0,1160,444),.5,.5,1.0,g=1.3,sat=1.4)
scene('Fire World','zpxwji',(24,2,468,344),.5,.5,1.0)
scene('Water World','m01iii',(81,59,438,354),.5,.5,1.0,lo=35,hi=225,g=1.15,sat=1.35)
scene('Illusion World','p646dx',(29,460,552,898),.5,.45,1.0)
scene('Beast World','dj4oim',(13,8,532,442),.5,.5,1.0,g=1.15)
scene('Death World','ikdlc7',(630,522,1074,802),.52,.5,1.0,lo=48,g=1.1)
scene('The Void','dj4oim',(12,466,540,892),.5,.45,1.04,g=1.05)
scene('King Edward','dj4oim',(614,9,978,339),.5,.85,1.12,g=1.15,h=6)
scene('Void Headstone','93g4yf',(640,518,1140,886),.5,.38,1.35,g=1.35,sat=1.25)
scene('Suicidal Possession','ikdlc7',(0,2,484,390),.475,.55,1.7,lo=40,g=1.15,sat=1.3)
scene('Ruus Hardy','vleeir',(655,2,1190,442),.5,.5,1.0,lo=12,h=5,g=1.0,sat=1.5)
scene('Fall of Eclipse','tdf8rn',(50,2,586,442),.5,.5,1.12,lo=12,h=5,g=1.15,sat=1.15)
scene('The One-Eyed Crown','tfipuj',(50,457,584,888),.5,.55,1.05,lo=10,h=5,g=1.2,sat=1.15)
# slime on the floor of a White Rain chamber
b=lv(cov(den(box('p646dx',(2,8,532,446))),.45,1,1.25),30,240,.95,1.1); b=(cv2.GaussianBlur(b,(0,0),1.2)*.72).astype('uint8')
q=box('zpxwji',(54,494,376,812)).copy(); f=q[:,::-1]; c=158
X=np.arange(322); w=np.clip((X-226)/14.,0,1)[None,:,None]; mir=np.roll(f,2*c-321,1); q=(q*(1-w)+mir*w).astype('uint8'); globals()['TMPQ']=q
_b=box; box=lambda k,b: TMPQ if k=='zpxwji' else _b(k,b)
o,a=cut('zpxwji',(0,0,1,1),30); box=_b; o=lv(o,42,190,1.15,1.35); im,A=put(b,o,a,500,505,640,sh=(6,34,20,.75)); im=glow(im,470,560,300,(90,130,10),.28); fin(im,'Acid Slime')
# Dorado's Ashes on the tower's stone
b=lv(cov(den(box('m6kweo',(759,21,1158,352))),.5,0,1.35),38,190,1.2,1.2); b=cv2.GaussianBlur(b,(0,0),2)
im0=den(box('z7a82g',(21,467,338,794)),5,3); P=(np.array([(60,654),(66,628),(110,592),(212,590),(292,541),(308,548),(313,582),(225,680),(196,664),(188,738),(130,734),(66,729)])-[21,467])*3
a0=np.zeros(im0.shape[:2],'uint8'); cv2.fillPoly(a0,[P.astype('int32')],1); a0=cv2.GaussianBlur(a0.astype('float32'),(0,0),1.8); ys,xs=np.where(a0>.3); sl=np.s_[ys.min():ys.max(),xs.min():xs.max()]; o,a=im0[sl],a0[sl]; o=lv(o,45,215,1.3,1.3); im,A=put(b,o,a,500,400,620,sh=(10,30,24,.8)); im=glow(im,500,300,280,(200,150,50),.22); fin(im,'Dorados Ashes')
# the katana against the cave wall, with darkness gathering round it
b=lv(cov(den(box('boakjy',(626,0,800,444))),.4,.35,1),38,200,1.1,1.2); b=(cv2.GaussianBlur(b,(0,0),5)*.55).astype('uint8'); b=glow(b,500,375,360,(80,40,120),.55)
o,a=cut('z7a82g',(34,36,389,400),40); o=lv(o,45,235,1.15,1.1); im,A=put(b,o,a,500,375,860,rot=8,sh=(14,30,14,.85))
hal=cv2.GaussianBlur(A,(0,0),16)*(1-A); im=np.clip(im+hal[...,None]*np.array([150,60,95],'float32')*.8,0,255).astype('uint8'); fin(im,'Shadow Tiger')
# the repair stone
s=den(box('93g4yf',(3,8,330,446)),6); w=s.shape[1]; pad=cv2.GaussianBlur(cv2.copyMakeBorder(s[:,:30],0,0,0,0,cv2.BORDER_REPLICATE),(0,0),6)
big=cv2.copyMakeBorder(s,0,0,w//2,w//2,cv2.BORDER_REFLECT_101); q=big.shape[1]; 
L=cv2.resize(cv2.GaussianBlur(s[:,2:70],(0,0),7),(w//2+60,s.shape[0])); R=cv2.resize(cv2.GaussianBlur(s[:,-90:-4],(0,0),7),(w//2+60,s.shape[0]))
bgd=big.copy().astype('float32'); r1=np.clip((w//2+50-np.arange(q))/60.,0,1); r2=np.clip((np.arange(q)-(q-w//2-60))/50.,0,1)
bl=np.zeros_like(bgd); bl[:,:L.shape[1]]=L; br=np.zeros_like(bgd); br[:,-R.shape[1]:]=R
bgd=bgd*(1-r1-r2)[None,:,None]+bl*r1[None,:,None]+br*r2[None,:,None]
im=lv(cov(bgd.astype('uint8'),.5,.36,1.18),25,245,1.1,1.05); fin(im,'Smithy Shop')
