import sys,wave,struct,random,math
out,end=sys.argv[1],float(sys.argv[2])
lines=["СУМСКОЕ НАПРАВЛЕНИЕ","ГРУППА «АИДА»","ВЗВОД КОЛОВРАТА"]
t0=0.4; cps=0.055; gap=0.3; sr=48000
N=int(end*sr); buf=[0.0]*N
random.seed(7)
def click(t,amp,space=False):
    s=int(t*sr); L=int(0.03*sr)
    f=random.uniform(1800,2600)
    for i in range(L):
        if s+i>=N: break
        e=math.exp(-i/(sr*0.004))
        v=(random.uniform(-1,1)*0.7+0.3*math.sin(2*math.pi*f*i/sr))*e
        # low thunk
        v+=0.5*math.sin(2*math.pi*140*i/sr)*math.exp(-i/(sr*0.008))
        buf[s+i]+=v*amp*(0.5 if space else 1)
t=t0
for L in lines:
    for n,ch in enumerate(L):
        click(t+n*cps+random.uniform(-0.006,0.006),random.uniform(0.35,0.5),ch==" ")
    t+=len(L)*cps+gap
w=wave.open(out,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
w.writeframes(b"".join(struct.pack("<h",int(max(-1,min(1,x))*32000)) for x in buf));w.close()
