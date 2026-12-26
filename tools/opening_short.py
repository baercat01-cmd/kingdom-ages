# SUPERSEDED by tools/opening_nolan.py (2026-12-25, E01-88)
"""The official 66-second opening (E01-85): picture list P, voice list below. python tools/opening_short.py OUT.mp4"""
import sys,warnings; warnings.simplefilter("ignore")
import av,numpy as np
from PIL import Image,ImageDraw,ImageFont
from opening_cut import load,SR
B="C:/Users/baerc/KingsData/"; K=B+"shots/for-cody/"; W,H=1280,720
# picture: (file or None for black, from s, seconds, dissolve-in s, fade from black s, fade to black s)
P=[("P01-book-v1",0,6.0,0,1.2,0),("P01-page-v5",0,9.4,.8,0,0),("P01-inkroad-v1",0,6.6,.6,0,0),   # page: tools/opening_page.py, ink road: tools/opening_road.py
   ("P03-abraham-walk-v2",0.3,5.9,0,0,.9),(None,0,.6,0,0,0),("P04-well-taken-v2",0,5.9,0,.5,0),("P04-lambs-v1",0,8.0,0,0,1.0),
   ("CARD",0,3.6,0,.8,.8),(None,0,7.6,0,0,0),("P11-samuel-v1",2.0,6.0,0,.9,0),("P12-beersheba-v1",0,8.0,0,0,1.2),(None,0,1.0,0,0,0)]
F=[];mark={}
for i,(n,a,d,x,fi,fo) in enumerate(P):
    N=round(d*24); mark[i]=len(F)/24
    if n is None: fr=[np.zeros((H,W,3),"uint8")]*N
    elif n=="CARD":
        im=Image.new("RGB",(W,H)); ImageDraw.Draw(im).text((W/2,H/2),"About a thousand years later",font=ImageFont.truetype("C:/Windows/Fonts/georgia.ttf",40),fill=(225,217,200),anchor="mm"); fr=[np.asarray(im)]*N
    else:
        k0=round(a*24); fr=[]
        for k,f in enumerate(av.open(K+n+".mp4").decode(video=0)):
            if k>=k0: fr.append(f.to_ndarray(format="rgb24"))
            if len(fr)==N: break
        assert len(fr)>=N-2,(n,len(fr),N)
    fr=list(fr); M=len(fr); q=round(x*24)
    for k in range(M):
        g=min(1,(k+1)/(fi*24) if fi else 1,(M-k)/(fo*24) if fo else 1)
        if g<1: fr[k]=(fr[k]*g).astype("uint8")
    for k in range(q): w=(k+1)/(q+1); fr[k]=(F[len(F)-q+k]*(1-w)+fr[k]*w).astype("uint8")
    if q: del F[-q:]; mark[i]=len(F)/24
    F+=fr
T=len(F)/24; print({(P[i][0] or "black")+str(i):round(v,1) for i,v in mark.items()},"total",round(T,1))
V=load(B+"voices/narration/clean/prologue-take1-clean.wav"); A=np.zeros(int(T*SR)+SR)
# voice: (from, to, starts at)
well=mark[5]; card=mark[7]; sam=mark[9]
VO=((1.9,15.1,2.2),(15.3,23.15,mark[2]+2.1),(50.6,65.0,well-.1),(166.1,173.2,card+3.6),(178.3,187.2,sam+.5))
assert all(p[2]+p[1]-p[0]<=n[2] for p,n in zip(VO,VO[1:])) and VO[-1][2]+VO[-1][1]-VO[-1][0]<T,"voice lines overlap or run past the end"
for a,b,t in VO:
    v=V[int(a*SR):int(b*SR)].copy(); e=int(.08*SR); v[:e]*=np.linspace(0,1,e); v[-e:]*=np.linspace(1,0,e); i=int(t*SR); A[i:i+len(v)]+=v; print("voice",round(t,1),"-",round(t+b-a,1))
A=np.clip(A[:int(T*SR)],-.89,.89).astype("float32")
out=sys.argv[1]; c=av.open(out,"w",options={"movflags":"faststart"}); st=c.add_stream("libx264",rate=24); q=st.codec_context; q.width,q.height,q.pix_fmt=W,H,"yuv420p"; q.bit_rate=3_000_000; q.options={"preset":"medium","maxrate":"7000k","bufsize":"12000k"}
au=c.add_stream("aac",rate=SR,layout="mono")
for f in F:
    for p in st.encode(av.VideoFrame.from_ndarray(f,format="rgb24")): c.mux(p)
for p in st.encode(): c.mux(p)
for i in range(0,len(A),1024):
    x=av.AudioFrame.from_ndarray(np.ascontiguousarray(A[None,i:i+1024]),format="fltp",layout="mono"); x.sample_rate,x.pts=SR,i
    for p in au.encode(x): c.mux(p)
for p in au.encode(): c.mux(p)
c.close()
