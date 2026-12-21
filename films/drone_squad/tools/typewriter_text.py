import sys
out,end=sys.argv[1],float(sys.argv[2])
W=int(sys.argv[3]) if len(sys.argv)>3 else 848
k=W/848
lines=["СУМСКОЕ НАПРАВЛЕНИЕ","ГРУППА «АИДА»","ВЗВОД КОЛОВРАТА"]
font="/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
t0=0.4; cps=0.055; gap=0.3
fs=[int(24*k),int(20*k),int(20*k)]; x=int(40*k); dy=int(34*k)
y0=f"h-{int(130*k)}"
f=["[0:v]null"]
t=t0
for i,L in enumerate(lines):
    y=f"{y0}+{i*dy}"
    col="0xff3b30" if i==0 else "white"
    for n in range(1,len(L)+1):
        s=L[:n].replace("'","\u2019").replace(":","\\:")
        a=t+(n-1)*cps; b=t+n*cps if n<len(L) else end+1
        f.append(f"drawtext=fontfile={font}:text='{s}':x={x}:y={y}:fontsize={fs[i]}:fontcolor={col}:borderw={max(1,int(2*k))}:bordercolor=black@0.9:shadowcolor=black@0.7:shadowx={int(2*k)}:shadowy={int(2*k)}:enable='between(t,{a:.3f},{b:.3f})'")
    t+=len(L)*cps+gap
pass
open(out,"w").write(",".join(f)+"[v]")
