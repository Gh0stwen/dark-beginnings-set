s=open('art20.py').read(); exec(s.split("\nmoody('Magi Magus'")[0])
import sys
def one(n,k,b,B,cx,cy,w,t=34,rot=0,l=(34,235,1.2,1.2),sh=(14,18,20,.65),halo=None,P=None,rim=.35,z=None):
    if P: o,a=poly(k,P)
    else: o,a=cut(k,b,t)
    o=light(o,*l); im,A=put(B,o,a,cx,cy,w,rot=rot,sh=sh)
    if halo is not None: h_=cv2.GaussianBlur(A,(0,0),22)*(1-A); im=np.clip(im+h_[...,None]*np.array(halo[::-1],'float32')*rim,0,255).astype('uint8')
    if z: im=cov(im,*z)
    fin(im,n)

def mp(k,PS,HS=(),up=3,h=5,f=1.4,cutb=None,t=34,M=None):
    A_=np.array(sum(PS,[])) if PS else np.array([(cutb[0],cutb[1]),(cutb[2],cutb[3])])
    if cutb: A_=np.vstack([A_,[(cutb[0]+4,cutb[1]+4),(cutb[2]-4,cutb[3]-4)]])
    x0,y0=np.maximum(A_.min(0)-4,0); x1,y1=A_.max(0)+4; q=den(box(k,(x0,y0,x1,y1)),h,up); m=np.zeros(q.shape[:2],'uint8'); sc=lambda P:((np.array(P)-[x0,y0])*up).astype('int32')
    for P in PS: cv2.fillPoly(m,[sc(P)],1)
    for P in HS: cv2.fillPoly(m,[sc(P)],0)
    a=cv2.GaussianBlur(m.astype('float32'),(0,0),up*1.4); a=np.clip((a-.5)*3+.5,0,1)
    if cutb:
        bgc=np.median(q.reshape(-1,3),0); d=np.abs(q.astype('float32')-bgc).max(2); g=np.full(d.shape,2,'uint8'); g[d>t]=3; g[d>t*2.2]=1; g[d<t*.35]=0; g[m>0]=1
        if M:
            mm=np.zeros(m.shape,'uint8'); cv2.fillPoly(mm,[sc(M)],1); g[mm==0]=0
        cv2.grabCut(q,g,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); b=((g==1)|(g==3)).astype('uint8'); n,l,st,_=cv2.connectedComponentsWithStats(b); b=np.isin(l,[i for i in range(1,n) if st[i,4]>st[1:,4].max()*.03]).astype('float32'); a=np.maximum(a,b)
    a=cv2.GaussianBlur(a,(0,0),f); ys,xs=np.where(a>.3); sl=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; return q[sl],a[sl]
def two(n,oa,B,cx,cy,w,rot=0,l=(34,235,1.2,1.2),sh=(14,18,20,.65),halo=None,rim=.4):
    o,a=oa; im,A=put(B,light(o,*l),a,cx,cy,w,rot=rot,sh=sh)
    if halo is not None: h_=cv2.GaussianBlur(A,(0,0),22)*(1-A); im=np.clip(im+h_[...,None]*np.array(halo[::-1],'float32')*rim,0,255).astype('uint8')
    fin(im,n)
R={}
def r(f): R[f.__name__]=f; return f
