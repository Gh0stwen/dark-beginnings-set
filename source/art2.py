exec(open('art.py').read().split("scene('Human World'")[0])
q=cv2.copyMakeBorder(box('ffzssa',(656,2,1188,442)),0,0,28,28,cv2.BORDER_REFLECT_101); fin(lv(cov(den(q,4)),14,285,.95,1.5),'Ruus Hardy')
im=G('a07qxw').astype('float32')
r=im.mean((1,2)); env=cv2.GaussianBlur(cv2.dilate(r.reshape(-1,1),np.ones((13,1))),(1,41),sigmaX=1,sigmaY=6).ravel()
im=im*(env/np.maximum(r,1)).clip(1,2.2)[:,None,None]
im=cv2.sepFilter2D(im,-1,np.float32([.2,.6,.2]),cv2.getGaussianKernel(9,2.2).astype('float32'))
im=np.clip(im,0,255).astype('uint8'); im=cv2.fastNlMeansDenoisingColored(im,None,5,6,5,15)
fin(lv(cov(im,.5,.66,1.32),14,275,1.0,1.0),'Smithy Shop',sh=1.0)
