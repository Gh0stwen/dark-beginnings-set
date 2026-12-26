s=open('art10.py').read(); exec(s.split("\nscene('Belial'")[0])
q=box('2cstwp',(47,457,587,899)).copy().astype('float32'); r=np.random.default_rng(1)
def wipe(x0,y0,x1,y1):
    t=q[max(y0-4,0):y0,x0:x1].mean(0); b=q[y1:y1+5,x0:x1].mean(0); k=np.linspace(0,1,y1-y0)[:,None,None]
    q[y0:y1,x0:x1]=t*(1-k)+b*k+r.normal(0,2.2,(y1-y0,x1-x0,1))
wipe(18,20,216,66); wipe(320,20,520,66); wipe(482,112,508,162)
im=np.clip(q,0,255).astype('uint8'); im=cv2.copyMakeBorder(im,0,0,26,26,cv2.BORDER_REFLECT_101)
fin(lv(cov(den(im,4),.5,.5,1.0),10,235,1.35,1.25),'Balron')
