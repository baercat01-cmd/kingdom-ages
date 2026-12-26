import av,cv2,numpy as np,shutil
K="C:/Users/baerc/KingsData/shots/"
shutil.copy(K+"P04-king/v1/t1.mp4",K+"for-cody/P04-king-v1.mp4")
src=av.open(K+"P04-well-drive/v2/t1.mp4"); c=av.open(K+"for-cody/P04-well-drive-v2.mp4","w"); s=c.add_stream("libx264",rate=24); q=s.codec_context; q.width,q.height,q.pix_fmt=1280,720,"yuv420p"; q.options={"crf":"12","preset":"medium"}
a_in=src.streams.audio[0]; ao=c.add_stream("aac",rate=a_in.codec_context.sample_rate,layout=a_in.codec_context.layout.name); left=[]
for f in src.decode(video=0):
    x=f.to_ndarray(format="bgr24").astype("float32"); m=np.minimum(x[...,0],x[...,2])-x[...,1]                # pink = red and blue both above green
    m*=np.clip((np.arange(720)-205)/15,0,1)[:,None]*np.clip((880-np.arange(1280))/60,0,1); a=cv2.GaussianBlur(cv2.dilate(np.clip((m-1.5)/6,0,1),np.ones((9,9))),(0,0),2)[...,None]; y=(x@np.float32([.114,.587,.299]))[...,None]
    o=x*(1-a)+np.clip(y*np.float32([.86,1.0,1.08])*1.04,0,255)*a; o=np.clip(o,0,255).astype("uint8"); z=o[220:,:800].astype(int); left.append(((np.minimum(z[...,0],z[...,2])-z[...,1])>14).sum())
    for k in s.encode(av.VideoFrame.from_ndarray(o,format="bgr24")): c.mux(k)
for k in s.encode(): c.mux(k)
src=av.open(K+"P04-well-drive/v2/t1.mp4")
for f in src.decode(audio=0):
    for k in ao.encode(f): c.mux(k)
for k in ao.encode(): c.mux(k)
c.close(); print("pink pixels left, worst frame",max(left))
