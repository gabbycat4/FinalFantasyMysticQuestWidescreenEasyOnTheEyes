"""Draws the figures of README.md into docs/images/ (python3 docs/readme_figures.py), with the formulas the port uses."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
import math
os.makedirs(OUT, exist_ok=True)
BG,INK,MUT,GRID='#191919','#f2f2f0','#a8a7a2','#303030'
C1,C2,C3='#338ced','#00a888','#d28e05'
F='font-family="Inter,-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'
class S:
    def __init__(s,w,h,title,sub,alt):
        s.w,s.h=w,h; s.o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{alt}" {F}><title>{alt}</title><rect width="{w}" height="{h}" rx="12" fill="{BG}"/>']
        s.t(28,38,title,20,INK,w=600); s.t(28,62,sub,14,MUT)
    def t(s,x,y,t,z=14,c=MUT,a='start',w=400): s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{w}">{t}</text>')
    def l(s,x0,y0,x1,y1,c=GRID,w=1,d=''): s.o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>')
    def p(s,pts,c,w=2.5,step=False):
        if step: q=[pts[0]]; [q.extend([(b[0],a[1]),b]) for a,b in zip(pts,pts[1:])]; pts=q
        s.o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    def r(s,x,y,w,h,c,rx=0,o=1,st='',sw=1): s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{c}" fill-opacity="{o}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+'/>')
    def key(s,x,y,items):
        for c,t in items: s.l(x,y-5,x+22,y-5,c,3); s.t(x+30,y,t,14,INK); x+=46+len(t)*7.6
    def save(s,n): open(os.path.join(OUT,n),'w').write('\n'.join(s.o)+'\n</svg>\n')
def axes(s,x,y,w,h,xt,yt,xl,yl,xm,ym):
    for v,t in yt: Y=y+h-h*v/ym; s.l(x,Y,x+w,Y); s.t(x-10,Y+5,t,13,a='end')
    for v,t in xt: s.t(x+w*v/xm,y+h+22,t,13,a='middle')
    s.t(x+w/2,y+h+46,xl,13,a='middle'); s.t(x,y-12,yl,13)
# camera, port of UpdateCamera in the game's layer code (level "Soft", one direction)
def cam(moves,A0=1/16,M=12.):
    lag=v=run=0.;out=[]                       # lag = shown - real, v = shown speed
    for mv in moves:
        if mv or v==0: run=mv*mv/(2*(M-1)-mv) if mv else 0.
        fast=run>A0; A=run if fast else A0
        l0=lag-mv; err=-l0; e=abs(err)
        des=math.copysign(A*(math.sqrt(1+8*e/A)-1)/2 if fast else math.sqrt(2*A*e),err) if e>1e-6 else 0.
        lim=4*A if des*v<0 else A
        v+=max(-lim,min(lim,des-v))
        if fast and e<=A and abs(v)<=A*1.001: v=err
        lag=max(-M,min(M,l0+v))
        if abs(lag)<1/64 and abs(v)<A*1.001: lag=v=0.
        out.append((v,abs(lag)))
    return out
s=S(920,400,'Soft camera: the map starts and stops gently','Speed of the map on screen, in game pixels per step (60 steps a second). Calculated with the port’s own camera formula.','Line charts: the game camera jumps to full speed in one step; the soft camera ramps up and down for walking and for dashing')
for k,(nm,full) in enumerate((('Walking',1),('Dashing',2))):
    x=78+k*440;w=370;y=136;h=190;N=108; mv=[0]*4+[full]*64+[0]*40
    axes(s,x,y,w,h,[(i,str(i)) for i in(0,20,40,60,80,100)],[(v,str(v)) for v in((0,.5,1) if full==1 else(0,1,2))],'game steps','px per step',N,full*1.08)
    out=cam(mv); print(nm,'lag %.1f'%max(o[1] for o in out),'steps to full',next(i for i,o in enumerate(out) if o[0]>=.99*full)-3,'biggest change %.3f'%max(abs(b[0]-a[0]) for a,b in zip(out,out[1:])))
    X=lambda i:x+w*i/N; Y=lambda v:y+h-h*v/(full*1.08)
    s.p([(X(i),Y(v)) for i,v in enumerate(mv)],C3,2.5,True); s.p([(X(i),Y(o[0])) for i,o in enumerate(out)],C1,3)
    s.t(x+w,y-12,nm,15,INK,'end',600)
s.key(28,92,[(C3,'the game'),(C1,'with the soft camera')]); s.save('soft-camera.svg')
# still softening: 40 % x (1 - speed)
s=S(920,372,'Still softening: no snap when the picture stops','Walking for about a second, then standing still. Calculated with the port’s own formulas.','Line chart: softening fades from 40 percent to zero while walking and comes back to 40 percent after stopping, as slowly as the camera')
mv=[0]*12+[1]*64+[0]*42; A=[40*(1-min(1,abs(o[0]))) for o in cam(mv)]
x,y,w,h=78,122,800,180;N=117
axes(s,x,y,w,h,[(i*18,'%.1f s'%(i*.3)) for i in range(7)],[(v,'%d %%'%v) for v in(0,20,40)],'time','how much the picture is softened',N,46)
X=lambda i:x+w*i/N
s.r(X(12),y,X(76)-X(12),h,'#ffffff',0,.05); s.t((X(12)+X(76))/2,y+24,'walking',14,INK,'middle')
s.t(X(6),y+h-14,'still',14,INK,'middle'); s.t(X(107),y+h-14,'still',14,INK,'middle')
s.p([(X(i),y+h-h*v/46) for i,v in enumerate(A)],C1,3); s.save('still-softening.svg')
# widescreen: the map in memory
s=S(920,420,'Widescreen: the game already knows what is beyond the edge','One cell is one 16 × 16 map tile. A sketch, not a real map from the game.','Diagram: the whole map lies in the game memory; the 4:3 picture shows 256 pixels of it, the 16:9 picture 342')
z=2.0; cols,rows=26,17; ox,oy=460-cols*8*z*.5*1.0*1.0,84
ox=460-(cols*16*z*.5)
T=z*16*.58
ox=460-cols*T/2
def kind(c,r):
    if (c-5)**2/14+(r-11)**2/7<1: return '#3a4fae'
    if (c-20)**2/12+(r-4)**2/8<1: return '#6b6a63'
    if r in(8,) and 2<c<24: return '#8a7a52'
    return '#2f6b3a'
for c in range(cols):
    for r in range(rows): s.r(ox+c*T+.5,oy+r*T+.5,T-1,T-1,kind(c,r),1,.85 if (c+r)%2 else .7)
px=T/16; cx=ox+cols*T/2; cy=oy+rows*T/2+4
s.r(cx-171*px,cy-112*px*.86,342*px,224*px*.86,C1,0,.22,C1,3)
s.r(cx-128*px,cy-112*px*.86,256*px,224*px*.86,BG,0,.0,INK,2.5)
s.t(cx,cy-112*px*.86+20,'the 4:3 picture: 256 pixels',14,INK,'middle',600)
s.t(28,oy+rows*T+30,'Everything: the map as it lies in the game’s memory.',13); s.r(430,oy+rows*T+18,14,14,C1,3); s.t(452,oy+rows*T+30,'43 more pixels on each side, drawn from that map',14,INK); s.save('widescreen-map.svg')
# battle background
s=S(920,330,'Widescreen battles: the wall is wallpaper','The pattern repeats, so it can simply go on. A sketch, not the game’s own background.','Diagram: a battle background made of a repeating piece continues to both sides of the old picture')
z=2.3; x0=460-128*z; y=96; W0=x0-43*z
s.o.append(f'<clipPath id="b"><rect x="{W0:.1f}" y="{y}" width="{342*z:.1f}" height="160"/></clipPath><g clip-path="url(#b)">')
for k in range(-1,5):
    a=x0+k*64*z; new=False
    s.r(a,y,64*z,70,'#4a4a52' if not new else '#31557c')
    for j in range(2):
        q=a+(16+32*j)*z; s.r(q-9*z,y+14,18*z,56,'#2a2a30' if not new else '#1f3a57',18)
    s.l(a,y,a,y+70,BG,2)
for k in range(-3,20):
    a=x0+k*16*z; new=False
    for j in range(5): s.r(a+1+(8*z if j%2 else 0),y+71+j*18,16*z-2,16,'#7d6f55' if not new else '#3f6f9f',2,.8)
for a in(W0,x0+256*z): s.r(a,y,43*z,160,C1,0,.38)
s.o.append('</g>'); s.r(W0,y,342*z,160,'none',0,1,C1,2.5); s.r(x0,y,256*z,160,'none',0,1,INK,2.5)
s.l(x0,y+178,x0+64*z,y+178,INK,2); s.t(x0+32*z,y+198,'one piece of wall',13,INK,'middle'); s.r(560,y+186,14,14,C1,3); s.t(582,y+198,'the same pattern, going on',14,INK); s.save('widescreen-battles.svg')
# the moving bridge: 1 px every 6 steps
s=S(920,372,'The moving bridges: the same way, without the ticks','Where the pattern of a bridge is, over 40 game steps (two thirds of a second).','Line chart: the game moves the bridge one whole pixel every six steps; the port spreads each pixel over the six steps')
x,y,w,h=78,122,800,180;N=40
axes(s,x,y,w,h,[(i,str(i)) for i in range(0,41,6)],[(v,str(v)) for v in(0,2,4,6)],'game steps','pixels moved',N,7)
g=[(i//6) for i in range(N+1)]; X=lambda i:x+w*i/N; Y=lambda v:y+h-h*v/7
s.p([(X(i),Y(v)) for i,v in enumerate(g)],C3,2.5,True); s.p([(X(i),Y(max(0,i/6-1))) for i in range(6,N+1)],C1,3)
s.key(28,92,[(C3,'the game'),(C1,'shown')]); s.save('moving-bridges.svg')
# Fire: fixed colour red 0..31..0, one step a field, half math
s=S(920,372,'The Fire spell: a second of red, or none','How much red is laid over the whole background while the flames burn. From the game’s own numbers.','Line chart: red rises from zero to 31 and falls again, over and over; with Fire flash off it stays at zero')
N=124; axes(s,x,y,w,h,[(i*31,'%.1f s'%(i*31/60)) for i in range(5)],[(v,str(v)) for v in(0,10,20,31)],'time','red added (0 to 31)',N,35)
tri=[31-abs(31-i%62) for i in range(N+1)]; X=lambda i:x+w*i/N; Y=lambda v:y+h-h*v/35
s.p([(X(i),Y(v)) for i,v in enumerate(tri)],C3,3); s.p([(X(0),Y(0)),(X(N),Y(0))],C1,3.5)
s.key(28,92,[(C3,'original'),(C1,'Fire flash: Off')]); s.save('fire-flash.svg')
