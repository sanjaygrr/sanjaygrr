"""Draw the network's path in (rate, rate 1.1 ms ago, mean voltage), one frame per angle.

python simulate.py && python render.py all
img2webp -loop 0 -lossy -q 55 -m 4 -d 67 fr/*.png -o attractor.webp
Fonts are the macOS system ones.
"""
import os,sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
def emb(n,t0,t1,sm,lag,mode):
    d=np.load('network.npz');dt=.1
    r=np.histogram(d['t'],np.arange(0,700+dt/2,dt))[0]/12500/1e-4
    r=gaussian_filter1d(r,sm/dt);V=gaussian_filter1d(d['V'],sm/dt,axis=0)
    a,b=int(t0/dt),int(t1/dt);L=int(lag/dt)
    hot=r[a:b]
    if mode=='lag':X=np.c_[r[a:b],r[a-L:b-L],V[a:b,0]]
    else:X=np.c_[V[a:b,0],r[a:b]**.7,V[a:b,1]]
    X=(X-X.mean(0))/X.std(0)
    return X,(hot-hot.mean())/hot.std()
W,H=1600,640;N=120;UP=60;K=26
X,h=emb('SI',200,700,.35,1.1,'lag')
U,S,Vt=np.linalg.svd(X,full_matrices=False);Y=X@Vt.T;Y=Y/Y.std(0)*np.array([1.75,1.05,1.05])
n=len(Y);q=np.linspace(0,n-1,n*UP);P=CubicSpline(np.arange(n),Y)(q);hh=np.interp(q,np.arange(n),h)
hot=np.clip((hh-.55)/1.7,0,1)
F='/System/Library/Fonts/HelveticaNeue.ttc';M='/System/Library/Fonts/Menlo.ttc'
def splat(x,y,w):
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi;o=np.zeros(W*H)
    for dx,dy,f in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
        m=(xi+dx>=0)&(xi+dx<W)&(yi+dy>=0)&(yi+dy<H);o+=np.bincount((yi[m]+dy)*W+xi[m]+dx,(w*f)[m],W*H)
    return o.reshape(H,W)
def frame(i):
    u=i/N;th=.3+2*np.pi*u;c,s=np.cos(th),np.sin(th)
    y0=P[:,1]*c-P[:,2]*s;z0=P[:,1]*s+P[:,2]*c;x0=P[:,0];t=-.12
    x1=x0*np.cos(t)-y0*np.sin(t);y1=x0*np.sin(t)+y0*np.cos(t)
    z=1/(1-np.clip(z0,-5,4)*.07);x=x1*z*132+1100;y=H/2-y1*z*132
    d=np.minimum(np.r_[0,np.hypot(np.diff(x),np.diff(y))],3);w=d*np.clip(z,.5,1.5)**3.2
    L=len(P);ph=(np.arange(L)/L*K-u)%1        # comets: seamless, each moves to the next one's place
    tail=np.exp(-(1-ph)*9)*(ph>0)
    cold=splat(x,y,w*(1-hot));warm=splat(x,y,w*hot);com=splat(x,y,w*tail*3.2)
    o=np.zeros((H,W,3))
    for b,col,g in((cold,(.80,.84,.92),1),(warm,(1,.27,.09),1.55),(com,(1,.62,.36),1)):
        b=b*g;b=b*.085+gaussian_filter(b,1.6)*.10+gaussian_filter(b,12)*.13+gaussian_filter(b,60)*.10
        o+=b[...,None]*np.array(col)
    g=np.clip((np.arange(W)-430)/330,0,1);o*=(g*g*(3-2*g)*.96+.04)[None,:,None]
    o=1-np.exp(-o*1.25);o=np.clip(o,0,1)**1.12
    o=o*(1-np.array([.027,.031,.038]))+np.array([.027,.031,.038])
    
    im=Image.fromarray((o*255+.5).astype('uint8'));D=ImageDraw.Draw(im)
    f=ImageFont.truetype(F,74,index=0);m=ImageFont.truetype(M,21)
    for k,l in enumerate(('What 12,500','neurons do when','they agree.')):D.text((72,186+k*84),l,font=f,fill=(240,240,236))
    D.text((74,506),'500 ms of a simulated network:',font=m,fill=(140,146,156))
    D.text((74,536),'firing rate, its recent past, mean voltage',font=m,fill=(140,146,156))
    im.save(f'fr/{i:03d}.png')
if __name__=='__main__':
    os.makedirs('fr',exist_ok=True)
    r=range(N) if sys.argv[1]=='all' else [int(a) for a in sys.argv[1].split(',')]
    with Pool(4) as p:p.map(frame,r)
