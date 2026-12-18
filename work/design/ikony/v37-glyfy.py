"""Nové glyfy pro ke-ikony-v37.js (18. 12. 2026, majitel: „nezapomen taky na ikony - udelat nové“; výrobky Amway).
Vrstvy jako v GL: f výplň (vínový gradient), s tmavá, h lesk, c světlá, l čáry tmavé 1.1, l2 čáry světlé .8, t text. Plátno 24×24."""
import json, math
def f(x):
    s=('%.2f'%x).rstrip('0').rstrip('.'); return '0' if s in('-0','') else s
def pt(p): return f(p[0])+' '+f(p[1])
def circ(x,y,r): return 'M%s %sa%s %s 0 1 1 0 %sa%s %s 0 1 1 0 -%sz'%(f(x),f(y-r),f(r),f(r),f(2*r),f(r),f(r),f(2*r))
def ring(x,y,r,r2): # mezikruží (opačný směr vnitřku)
    return circ(x,y,r)+' M%s %sa%s %s 0 1 0 0 %sa%s %s 0 1 0 0 -%sz'%(f(x),f(y-r2),f(r2),f(r2),f(2*r2),f(r2),f(r2),f(2*r2))
def pol(c,a,r): a=math.radians(a); return (c[0]+r*math.cos(a),c[1]+r*math.sin(a))
def poly(ps): return 'M'+'L'.join(pt(p) for p in ps)+'z'
def line(*ps): return 'M'+'L'.join(pt(p) for p in ps)
def ell(x,y,rx,ry,rot=0,n=24):
    a=math.radians(rot); out=[]
    for i in range(n):
        t=2*math.pi*i/n; X,Y=rx*math.cos(t),ry*math.sin(t)
        out.append((x+X*math.cos(a)-Y*math.sin(a),y+X*math.sin(a)+Y*math.cos(a)))
    return poly(out)
def frame(b,t):
    dx,dy=t[0]-b[0],t[1]-b[1]; L=math.hypot(dx,dy); v=(-dy/L,dx/L)
    return lambda k,m:(b[0]+k*dx+m*v[0],b[1]+k*dy+m*v[1])
def leaf(b,t,w):
    P=frame(b,t)
    return 'M'+pt(b)+'C'+pt(P(.25,w*1.25))+' '+pt(P(.75,w*1.1))+' '+pt(t)+'C'+pt(P(.75,-w*1.1))+' '+pt(P(.25,-w*1.25))+' '+pt(b)+'z'
def rr(x,y,w,h,r): return 'M%s %sh%sa%s %s 0 0 1 %s %sv%sa%s %s 0 0 1 -%s %sh-%sa%s %s 0 0 1 -%s -%sv-%sa%s %s 0 0 1 %s -%sz'%(f(x+r),f(y),f(w-2*r),f(r),f(r),f(r),f(r),f(h-2*r),f(r),f(r),f(r),f(r),f(w-2*r),f(r),f(r),f(r),f(r),f(h-2*r),f(r),f(r),f(r),f(r))
def rotrect(cx,cy,w,h,a,r=0,n=5):
    ps=[]
    for sx,sy,st in((1,-1,-90),(1,1,0),(-1,1,90),(-1,-1,180)):
        ox,oy=sx*(w/2-r),sy*(h/2-r)
        if r:
            for i in range(n+1):
                q=math.radians(st+90*i/n); ps.append((ox+r*math.cos(q),oy+r*math.sin(q)))
        else: ps.append((ox,oy))
    a=math.radians(a); return poly([(cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)) for x,y in ps])
def drop(x,y,h,w): # špička nahoře v (x,y)
    k=h
    return 'M%s %sC%s %s %s %s %s %sA%s %s 0 0 1 %s %sC%s %s %s %s %s %sz'%(f(x),f(y),f(x+w*.28),f(y+k*.28),f(x+w/2),f(y+k*.45),f(x+w/2),f(y+k-w/2),f(w/2),f(w/2),f(x-w/2),f(y+k-w/2),f(x-w/2),f(y+k*.45),f(x-w*.28),f(y+k*.28),f(x),f(y))
def star(x,y,R,k=.3,n=4,rot=-90):
    ps=[]
    for i in range(2*n): ps.append(pol((x,y),rot+180*i/n,R if i%2==0 else R*k))
    return poly(ps)
def band(cen,w,taper=None):
    L=[];R=[];n=len(cen)
    for i,c in enumerate(cen):
        a=cen[max(i-1,0)];b=cen[min(i+1,n-1)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        v=(-(b[1]-a[1])/d,(b[0]-a[0])/d); ww=w*(taper(i/(n-1)) if taper else 1)
        L.append((c[0]+ww*v[0],c[1]+ww*v[1])); R.append((c[0]-ww*v[0],c[1]-ww*v[1]))
    return poly(L+R[::-1])
def bez(p0,p1,p2,p3,n=14):
    o=[]
    for i in range(n+1):
        t=i/n;u=1-t
        o.append(tuple(u**3*p0[j]+3*u*u*t*p1[j]+3*u*t*t*p2[j]+t**3*p3[j] for j in(0,1)))
    return o
G={}
# ---- vlasy ----
G['tint']={ # štětec na barvu + kapka
 's':rotrect(15.9,7.2,10.6,2.1,-45,.9),
 'f':rotrect(10.4,12.7,4.4,5.6,-45,.6)+' '+drop(18.6,13.2,7.6,5),
 'c':rotrect(7.1,16.0,5.6,5.4,-45,.4),
 'l':' '.join(line(pol((9.0,14.1),45,k),(pol((4.9,18.2),45,k*1.15))) for k in(-2,-.7,.7,2)),
 'h':ell(17.5,17.6,.5,1.2,10)}
G['splitend']={ # pramen s roztřepenými konečky
 'f':'M7.6 2h8.2c1 3.6 1 7.2.2 10.8 1 2.8 2.6 5.2 4.8 7.2-2.9-.5-5-1.9-6.5-4 0 2.4-.5 4.5-1.7 6.2-1.3-1.8-1.8-3.9-1.7-6.3-1.6 2.2-3.8 3.6-6.8 4.1 2.2-2.1 3.8-4.5 4.6-7.3C7.4 9.2 7 5.6 7.6 2z',
 'l2':'M10 3c-.4 3.6-.2 7 .7 10.2 M13.4 3c.3 3.6.2 7-.6 10.2',
 'l':'M20.6 14.6l1.3 1 M3.6 14.4l-1.4 1'}
def wave(x,amp,n=22,y0=2.4,y1=21.6,ph=0): return [(x+amp*math.sin(ph+2*math.pi*i/n*1.05),y0+(y1-y0)*i/n) for i in range(n+1)]
G['smooth']={ # hladké prameny + lesk
 'f':' '.join(band(wave(x,1.9),1.25,lambda t:.35+.65*math.sin(math.pi*min(max(t,.02),.98))**.5) for x in(5.4,9.1,12.8)),
 'h':band(wave(8.7,1.9)[6:12],.28),
 's':star(19,6.6,3.9,.26)+' '+star(18.4,15.4,2.3,.28)}
G['oilhair']={ # pramínky a kapka mazu
 'f':drop(12,6.4,15.4,11.2),
 'h':'M8.2 16.2c.1-2 .9-3.7 2-5.3-.5 1.8-.9 3.6-1 5.3-.2.5-.8.5-1 0z',
 'l':'M4.2 2.2c-.6 5.6-.4 11 .7 16 M19.8 2.2c.6 5.6.4 11-.7 16 M12 1.8v2.4',
 'c':circ(14.2,16.2,1.1)+' '+circ(11.6,18.4,.7)}
G['volume']={ # jemné vlasy – tenké prameny s objemem (šipky nahoru)
 'l':'M3.6 21c1.2-5.4 3-9.4 5.6-12.6 M7.4 21c.7-4.4 1.6-7.8 3-10.8 M20.4 21c-1.2-5.4-3-9.4-5.6-12.6 M16.6 21c-.7-4.4-1.6-7.8-3-10.8 M12 21v-9',
 'f':poly([(12,2),(16.6,7.4),(13.6,7.4),(13.6,11.4),(10.4,11.4),(10.4,7.4),(7.4,7.4)]),
 'h':poly([(11.6,3.8),(9.2,6.7),(11,6.7)])}
G['comb']={ # hřeben a vločky
 'f':rr(2.6,9.2,18.8,3.8,1.6)+' '+' '.join(rr(3.5+2.02*i,11.6,1.15,8.6,.5) for i in range(9)),
 'h':rr(4.2,10,13.6,.8,.4),
 's':circ(5.4,5.6,1.1)+' '+circ(10.2,3.6,.85)+' '+circ(14.6,6,1.2)+' '+circ(18.8,3.9,.8)}
G['dryer']={ # fén
 'f':'M9.2 4.4h5.4a5 5 0 0 1 0 10h-1l1.5 6.2a1.1 1.1 0 0 1-1.1 1.4h-2.4a1.1 1.1 0 0 1-1.1-.9L9.2 14.4z M9.6 4.6L6.6 5.8v7.2l3 1.2z',
 'c':circ(14.6,9.4,2.7),
 's':circ(14.6,9.4,1.2),
 'l':'M4.4 6.6c-1 .6-1.6-.5-2.8.2 M4.4 9.5c-1 .6-1.6-.5-2.8.2 M4.4 12.4c-1 .6-1.6-.5-2.8.2',
 'h':'M10.4 5.6h3.8c.6 0 .6.7 0 .7h-3.8z'}
S=(12,12)
G['sunflower']={
 'f':' '.join(leaf(pol(S,a,3.4),pol(S,a,10.4),1.75) for a in range(0,360,24)),
 's':circ(12,12,4.7),
 'c':' '.join(circ(*pol(S,a,r),.42) for r,st in((1.35,72),(2.75,40)) for a in range(0,360,st))+' '+circ(12,12,.42)}
def man(x,hy,hr,by,bw,bh): # postava
    return circ(x,hy,hr)+' '+'M%s %sc0-%s %s-%s %s-%ss%s %s %s %sv%sh-%sz'%(f(x-bw/2),f(by+bh*.45),f(bh*.45),f(bw*.2),f(bh*.45),f(bw/2),f(bh*.45),f(bw/2),f(0),f(bw/2),f(bh*.45),f(bh*.55),f(bw))
G['family']={
 'f':man(6.9,5.4,2.7,9.1,8,12.2)+' '+man(17.1,5.4,2.7,9.1,8,12.2),
 's':man(12,12.2,2.1,14.9,6,6.6),
 'h':circ(6,4.6,.6)+' '+circ(16.2,4.6,.6)}
# ---- tělo a ústa ----
G['rollon']={
 'f':'M6 10.2h8.4c1 2.6 1.4 5 1.1 8.2-.1 1.7-1 3.1-2.6 3.1H7.5c-1.6 0-2.5-1.4-2.6-3.1-.3-3.2.1-5.6 1.1-8.2z '+drop(19.2,3.6,7,4.4),
 's':rr(5.6,8.2,9.2,2.4,.7),
 'c':'M6.8 8.2a3.4 3.9 0 0 1 6.8 0z '+rr(7,13.4,6.4,4.6,1),
 'l':'M16 10.6l6.4-6.8',
 'h':'M6.5 12.2c-.6 2-.8 4.2-.6 6 .1.4.6.4.6 0-.1-2 .1-4 .6-5.8 0-.4-.5-.5-.6-.2z'}
def cent(cx,cy,R,st,n=15): # list pupečníku (okrouhlý, vroubkovaný, zářez u řapíku)
    ps=[]
    for i in range(121):
        a=st+14+332*i/120; r=R*(1+.055*math.cos(math.radians((a-st)*n)))
        ps.append(pol((cx,cy),a,r))
    ps.append(pol((cx,cy),st,R*.25)); return poly(ps)
G['centella']={
 'f':cent(9.6,9.4,7.4,65)+' '+cent(18.4,16.4,4.1,160,11),
 'l':line((10.4,11.2),(12.2,16),(12.4,22.4))+' M17 16.9c-2 .9-3.6 2.4-4.4 5.2',
 'l2':' '.join(line(pol((10,10.4),65+a,1),pol((9.6,9.4),65+a,5.7)) for a in(55,95,135,180,225,265,305))+' '+' '.join(line(pol((17.6,16.7),160+a,.6),pol((18.4,16.4),160+a,3)) for a in(90,140,180,220,270))}
seeds=[(8.2,13.6,-25),(13,12.4,15),(17.2,14.8,-40),(6.2,18.4,20),(11,17.6,-8),(15.6,19.4,30)]
G['chia']={
 'f':' '.join(ell(x,y,2.5,1.75,r) for x,y,r in seeds)+' '+leaf((12,10),(5.2,3.4),2)+' '+leaf((12,10),(18.8,3.4),2),
 'h':' '.join(ell(x-.8,y-.6,.75,.38,r) for x,y,r in seeds),
 'l2':'M11 9L6.8 4.9 M13 9l4.2-4.1',
 'l':'M12 10.4V8.2'}
G['bamboo']={
 'f':' '.join(rr(6.2,y,3.7,5.6,.8) for y in(2,8,14))+' M6.2 20.6h3.7V22H6.2z '+' '.join(rr(12.4,y,3.1,5.1,.7) for y in(5.2,10.7,16.2))+' '+leaf((15.4,10.4),(22.4,6.6),1.5)+' '+leaf((15.4,10.6),(22,12.4),1.3)+' '+leaf((6.4,13.6),(1.2,9.6),1.2),
 'h':' '.join(rr(7,y+.9,.7,3.6,.35) for y in(2,8,14)),
 's':' '.join(rr(5.7,y,4.7,.8,.4) for y in(7.4,13.4,19.6))+' '+' '.join(rr(12,y,3.9,.7,.35) for y in(10.1,15.6,21.1))}
G['scrub']={
 'l':'M20.6 9.6A9.2 9.2 0 1 0 21 13.4 M21.6 5.6l-.8 4.2-4.2-.6',
 'f':' '.join(circ(*p) for p in((9,9.4,2),(13.8,8.6,1.4),(15.8,12.6,1.9),(11.6,13.6,1.5),(8.2,14.6,1.3),(13,17,1.7),(17.2,16.4,.9))),
 'h':' '.join(circ(x-.5,y-.5,r*.3) for x,y,r in((9,9.4,2),(15.8,12.6,1.9),(13,17,1.7)))}
def rod(x,y,L,w,a): return rotrect(x,y,L,w,a,w/2-.01)
G['prebiotic']={
 'f':circ(12,12,9.8),
 'c':rod(8.6,8.8,5.6,2.3,-35)+' '+rod(15.2,10.2,5.6,2.3,40)+' '+rod(9.6,15.4,5.6,2.3,20)+' M15.3 14.2h1.5v1.5h1.5v1.5h-1.5v1.5h-1.5v-1.5h-1.5v-1.5h1.5z',
 'h':'M4.6 9.6c.9-2.6 2.9-4.6 5.5-5.4-2.1 1.3-4 3.1-5.5 5.4z'}
G['lacto']={
 'f':rod(8.2,7.4,9.2,4,-30)+' '+rod(16,12.2,9.2,4,35)+' '+rod(8.4,17,9.2,4,8),
 'h':rod(7.6,6.5,5,.8,-30)+' '+rod(16.2,10.9,5,.8,35)+' '+rod(8.2,15.9,5,.8,8),
 'l':'M12.4 4.8c1.4-.3 1.8-1.6 3.2-1.6s1.8 1 3 .8 M3.8 9.8c-1.2.6-1 1.8-2.2 2.4 M19.8 15.2c.4 1.4 1.8 1.4 2 2.8 M13.2 17.8c1.4 0 1.8 1.2 3 1.2s1.6 1 2.8 1',
 'c':circ(8.6,7.1,.55)+' '+circ(16.2,12.4,.55)+' '+circ(8.6,17,.55)}
TOOTH='M7.5 3.5c1.6 0 2.8.9 4.5.9s2.9-.9 4.5-.9c2.6 0 3.8 2.4 3.3 5.4-.5 3-1.6 4.5-2 7.6-.4 2.8-1 5-2.4 5-1.6 0-1.6-4.6-3.4-4.6S10.2 21 8.6 21c-1.4 0-2-2.2-2.4-5-.4-3.1-1.5-4.6-2-7.6-.5-3 .7-5.4 3.3-5.4z'
G['fluoride']={'f':TOOTH,'c':'M9.8 6.8h5v1.8h-3v1.5h2.6v1.7h-2.6v3h-2z','h':'M7 5.5c-1.4.2-2 1.6-1.7 3.2.2 1 .5 1.6.8 2.5.1-2 .4-4.3.9-5.7z'}
G['plaque']={
 'f':'M8 9.6c1.3 0 2.4.7 4 .7s2.7-.7 4-.7c2.3 0 3.4 2 3 4.4-.4 2.3-1.3 3.3-1.6 5-.3 2-.8 3.2-1.9 3.2-1.4 0-1.6-3.2-3.5-3.2s-2.1 3.2-3.5 3.2c-1.1 0-1.6-1.2-1.9-3.2-.3-1.7-1.2-2.7-1.6-5-.4-2.4.7-4.4 3-4.4z',
 's':rr(2,2.4,20,2.5,1.2),
 'c':' '.join(rr(3.4+1.55*i,4.7,1.1,3.5,.35) for i in range(6)),
 'l':'M18.6 8.2v2 M17.6 9.2h2 M21 12.2v1.6 M20.2 13h1.6',
 'h':'M7.8 11.2c-1.2.3-1.6 1.5-1.2 3 .1.5.6.4.6 0 0-1.2.3-2.2.9-2.7.1-.2-.1-.4-.3-.3z'}
G['breath']={
 'f':'M1.8 13.2C5 9.4 8 8 11.2 9.8 14.4 8 17.4 9.4 20.6 13.2c-2.6 4.8-6 6.8-9.4 6.8s-6.8-2-9.4-6.8z',
 'c':'M5 13.2c2-1 4.2-1.4 6.2-1.4s4.2.4 6.2 1.4c-2 1.5-4.2 2-6.2 2s-4.2-.5-6.2-2z',
 'l':'M9 13.3v1.5 M11.2 13.1v2 M13.4 13.3v1.5',
 's':star(18.6,5.2,3.6,.27)+' '+star(12.6,4.6,2,.28),
 'h':'M5.2 11.4c1.4-1.1 2.9-1.4 4.4-1-.1.4-3 .4-4.1 1.4z'}
# ---- rostliny a složky ----
def acer(x,y,r): return 'M%s %s'%(f(x),f(y-r*.72))+'c%s -%s %s -%s %s %sc%s %s %s %s -%s %sc-%s %s -%s %s -%s 0c-%s -%s -%s -%s -%s -%sc-%s -%s %s -%s %s -%sz'%tuple(f(v) for v in(r*.45,r*.55,r*1.1,r*.2,r*1.12,r*.75,r*.02,r*.6,-r*.3-0,r*1.0,r*.75,r*1.1,r*.25,r*.12,r*.5,r*.12,r*.74,r*.55,r*.3,r*.95,r*.6,r*.95*.1,r*.0,r*.5,r*.4,r*1.3,r*.55))
G['acerola']={
 'f':circ(6.2,15.8,3.3)+' '+circ(9.6,15.8,3.3)+' '+circ(7.9,17.6,3.3)+' '+circ(15.4,16.8,3)+' '+circ(18.6,16.8,3)+' '+circ(17,18.4,3)+' '+leaf((13,5.4),(21.6,6.2),2.5),
 'l':'M8 13C8.2 9 9.8 6 13 4.4 M17 14.2c-.4-4-1.6-7.4-4-9.8 M11.6 2.2l1.6 2.4',
 'l2':'M7.9 14.2c-.5 1.8-.5 3.4 0 5 M17 15.4c-.4 1.6-.4 2.8 0 4.2 M14.4 5.6l5.6.5',
 'h':circ(5.2,14.8,.8)+' '+circ(14.6,16,.7)}
G['garlic']={
 'f':'M10.9 2.2c.8.4 1.6.4 2.3 0 0 2.6.6 4.6 2.2 6.2 2.6 1.6 4.8 3.6 4.8 6.8 0 3.6-3.4 5.6-8.2 5.6s-8.2-2-8.2-5.6c0-3.2 2.2-5.2 4.8-6.8 1.6-1.6 2.2-3.6 2.3-6.2z',
 'l2':'M11.5 7c-3.2 3.4-4.2 8-2.6 12.6 M12.5 7c3.2 3.4 4.2 8 2.6 12.6 M12 8v12',
 'l':'M10 21.4l-.6 1.2 M12 21.6v1.2 M14 21.4l.6 1.2',
 'h':'M5.6 15c.2-1.9 1.2-3.2 2.8-4.4-1 1.5-1.6 3-1.8 4.6-.2.4-.9.3-1-.2z'}
def gink():
    c=(12,16.2);ps=[(12,16.2)]
    for i in range(61):
        a=-166+152*i/60; d=abs(a+90)
        r=13.2*(1+.018*math.cos(math.radians(a*22)))*(1-.07*math.cos(math.radians((a+90)*2)))
        if d<7: r*=.62+.38*(d/7)**.8
        ps.append(pol(c,a,r))
    return poly(ps)
G['ginkgo']={'f':gink(),'l2':' '.join(line(pol((12,16.2),a,2.2),pol((12,16.2),a,10.4)) for a in(-156,-141,-126,-111,-69,-54,-39,-24)),'l':'M12 15.8c-.2 2.6.4 4.8 2 6.8'}
def serr(b,t,w,n=7): # pilovitý list
    P=frame(b,t);up=[];dn=[]
    for i in range(n*2+1):
        k=i/(n*2); m=w*math.sin(math.pi*k**.8)**.9 if 0<k<1 else 0
        if i%2==0: m*=1.0; kk=k+.035
        else: m*=1.18; kk=k
        kk=min(kk,1) if 0<k<1 else k
        up.append(P(kk,m)); dn.append(P(kk,-m))
    return poly(up+dn[::-1])
def serrv(b,t,w,ks=(.28,.48,.68)):
    P=frame(b,t); return line(P(.04,0),P(.9,0))+' '+' '.join(line(P(k-.1,0),P(k+.07,w*.62))+' '+line(P(k-.1,0),P(k+.07,-w*.62)) for k in ks)
G['nettle']={
 'f':serr((11.2,21),(12.8,2),5.6)+' '+serr((11.6,21),(21.8,14.6),2.3,5)+' '+serr((11.2,21),(1.8,15.6),2.3,5),
 'l2':serrv((11.2,21),(12.8,2),5.6)+' '+line((13.4,20),(20,15.8))+' '+line((9.6,20.2),(3.6,16.6)),
 'l':'M11.3 20.6v2.4'}
B=(12,11.4)
G['thistle']={
 'f':circ(12,12.6,4.7)+' '+' '.join(leaf(pol((12,12.6),a,3.6),pol((12,12.6),a,7.6),1.1) for a in(150,120,60,30,180,0))+' '+' '.join(leaf((12+d*.34,9.4),(12+d,1.6+abs(d)*.36),1) for d in(-6.4,-4.2,-2.1,0,2.1,4.2,6.4)),
 'l2':'M8.4 11.6q1.8 1.5 3.6 0 1.8 1.5 3.6 0 M8.6 14q1.7 1.5 3.4 0 1.7 1.5 3.4 0',
 'l':'M12 17.4v5.4',
 's':leaf((12,21.6),(19.4,18.4),1.3)+' '+leaf((12,21.6),(4.6,18.4),1.3)}
G['sawpalm']={
 'f':' '.join(leaf(pol((12,15.6),a,1.2),pol((12,15.6),a,12.6 if abs(a+90)<70 else 10.6),1.25) for a in range(-180,1,20)),
 's':circ(12,15.6,2),
 'l':'M12 17v6 M12 18.6l1.4-.8 M12 20.2l-1.4-.8 M12 21.8l1.4-.8'}
G['rhodiola']={
 'f':' '.join(leaf((12,y),(12+s*w,y-2.4),1.35) for y,w in((20.6,7.6),(17,7.2),(13.4,6)) for s in(-1,1))+' '+' '.join(circ(*p) for p in((12,6,2),(8.6,7,1.8),(15.4,7,1.8),(10,3.8,1.6),(14,3.8,1.6),(12,9,1.7))),
 'l':'M12 22.8V10',
 'c':' '.join(circ(x,y,.55) for x,y in((12,6),(8.6,7),(15.4,7),(10,3.8),(14,3.8),(12,9)))}
stem=bez((4,20.5),(7,14),(12,7),(20.6,3.4),20)
bw=[]
for i,k in enumerate((3,6,9,12,15,18)):
    p=stem[k];q=stem[min(k+1,20)];a=math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])); L=5.2-.35*i
    bw+=[leaf(p,pol(p,a-62,L),1.25),leaf(p,pol(p,a+62,L),1.25)]
G['boswellia']={'f':' '.join(bw)+' '+leaf(stem[19],(22.6,2),1)+' '+drop(17.4,12.8,5.6,3.6)+' '+drop(13.4,16.4,5.4,3.4)+' '+drop(19.6,18,4.2,2.8),'l':'M'+'L'.join(pt(p) for p in stem),'h':ell(16.6,16.4,.4,.8)+' '+ell(12.6,19.9,.4,.8)}
G['spirulina']={'f':band([(3.2+17.6*i/90+2.5*math.sin(2*math.pi*i/90*3.5),12+6.2*math.cos(2*math.pi*i/90*3.5)) for i in range(91)],1.15,lambda t:.45+.55*min(1,6*t,6*(1-t))),
 'h':' '.join(circ(x,y,.5) for x,y in((7.2,6),(12.4,6),(17.4,6)))}
G['soy']={
 'f':'M2.6 8.4C6 5.6 9.6 8.2 12.6 10.4c3 2.2 6 4.6 9 7.8-4.4 2.6-8.8 1.6-12.2-1-3.4-2.4-5.6-5.4-6.8-8.8z '+leaf((4,8),(11.6,2.6),2.1),
 'c':circ(8,11.2,2)+' '+circ(12.2,14.2,2.2)+' '+circ(16.6,16.8,1.9),
 'l':'M2.8 8.4L1.4 6.2','l2':'M5.4 7L10 3.8','h':''}
G['soy'].pop('h')
G['pomegranate']={
 'f':circ(12,14,8.2)+' M9 6.8L7.4 1.8l2.9 1.6L12 1.2l1.7 2.2 2.9-1.6L15 6.8z',
 'c':'M12 9.6c3.2 0 5.2 1.8 5.2 4.6s-2 4.8-5.2 4.8-5.2-2-5.2-4.8 2-4.6 5.2-4.6z',
 's':' '.join(drop(x,y,2.7,1.8) for x,y in((9.4,11),(12,10.4),(14.6,11),(8.4,13.9),(10.9,13.7),(13.2,13.7),(15.6,13.9),(10.2,16.2),(13.9,16.2))),
 'h':'M5 12.4c.5-1.9 1.5-3.3 3-4.3-1 1.4-1.7 2.9-2 4.5-.2.4-.9.3-1-.2z'}
cur=[(9.2,9),(14.8,9),(8,13),(12,12),(16,13),(9.8,16.6),(14.2,16.6),(12,20.2)]
G['currant']={
 'f':' '.join(circ(x,y,2.25) for x,y in cur)+' '+leaf((12,5),(4.2,1.8),2)+' '+leaf((12,5),(19.8,1.8),2),
 'h':' '.join(circ(x-.75,y-.75,.6) for x,y in cur),
 'l':'M12 2.6v7',
 'l2':'M10.6 4.4L6 2.5 M13.4 4.4L18 2.5',
 's':' '.join(circ(x+.2,y+1.8,.5) for x,y in cur)}
umb=[(4.4,8.8),(8,6),(12,4.8),(16,6),(19.6,8.8),(8.4,10.6),(12,9.6),(15.6,10.6)]
G['umbel']={
 'f':' '.join(circ(x,y,2.15) for x,y in umb)+' '+leaf((12,20.4),(20.6,16.4),1.7)+' '+leaf((12,20.4),(3.4,16.4),1.7),
 'l':' '.join('M12 18.4L%s'%pt((x,y+2)) for x,y in umb)+' M12 18v5',
 'h':' '.join(circ(x-.7,y-.7,.55) for x,y in umb)}
G['ginseng']={
 'f':'M9.8 8.2c1.4-.9 3-.9 4.4 0 1.8 1.2 2.2 3.2 1.4 5 1.6.6 3.2 1.6 4.8 3.4-2-.8-3.6-1.2-5.2-1.2.2 1.6 1 3.4 2.6 5.4-2.4-1.2-4-2.6-5-4.4-.4 2.2-1.4 4.2-3.4 6.2.4-2.8.2-5-.4-7-1.6.2-3.4.8-5.4 2.2 1.4-2.4 2.9-3.9 4.5-4.7-.8-1.8-.2-3.7 1.7-4.9z '+leaf((12,7.6),(5,3.6),1.7)+' '+leaf((12,7.6),(19,3.6),1.7)+' '+leaf((12,7.6),(12,.8),1.6),
 'l2':'M10 11.2h2.2 M12.4 12.8h2 M10.4 14.2h1.6',
 'h':''}
G['ginseng'].pop('h')
# ---- sport a doplňky ----
G['shaker']={
 'f':'M6 7.6h12l-1.3 13a1.8 1.8 0 0 1-1.8 1.6H9.1a1.8 1.8 0 0 1-1.8-1.6z',
 's':rr(5.2,4.4,13.6,3.4,1)+' '+rr(9.4,1.8,5.2,3,1),
 'c':'M10 10.4h3.1a2.6 2.6 0 0 1 0 5.2h-1.2v2.6H10z M11.9 12.1v1.8h1.1a.9.9 0 0 0 0-1.8z',
 'h':'M7.4 9.4l.8 9.4c0 .5.7.5.7 0l-.6-9.4z'}
G['power']={
 'f':rr(1.4,12.6,2.6,6.4,1)+' '+rr(4.2,10.6,3.2,10.4,1.2)+' '+rr(16.6,10.6,3.2,10.4,1.2)+' '+rr(20,12.6,2.6,6.4,1),
 's':rr(7,14.6,10,2.4,.4)+' M13.2 1.4L8.4 8.2h2.9l-1 4.6 5.3-6.6h-3z',
 'h':rr(5,11.8,.8,7.4,.4)+' '+rr(17.4,11.8,.8,7.4,.4)}
hx=lambda c,r:[pol(c,-90+60*i,r) for i in range(6)]
G['amino']={
 'f':circ(5,17.4,2.6)+' '+circ(12,13.4,2.9)+' '+circ(19,17.4,2.6)+' '+circ(12,5,2.6),
 'l':line((7.2,16.2),(9.6,14.8))+' '+line((14.4,14.8),(16.8,16.2))+' M11.3 7.6v2.9 M12.7 7.6v2.9',
 'c':'M11.1 12.4h1.8v2h-1.8z',
 'h':' '.join(circ(x-.8,y-.9,.65) for x,y in((5,17.4),(19,17.4),(12,5)))+' '+circ(10.9,12,.6)}
G['amino']['c']='M4.2 16.9h1.6v1H4.2z M18.2 16.9h1.6v1h-1.6z M11.5 3.8h1v.8h.8v1h-.8v.8h-1v-.8h-.8v-1h.8z'
G['electro']={
 'f':drop(7.8,4.4,15.4,9.8)+' '+drop(17.6,2,11.4,7.2),
 'c':'M7 12h1.6v2h2v1.6h-2v2H7v-2H5V14h2z M15.8 8.6h3.6v1.5h-3.6z',
 'l':'M15.8 16.4c1.2-.9 2.4.9 3.6 0s1.6-.5 2.4-.2 M15.2 19.6c1.2-.9 2.4.9 3.6 0s1.6-.5 2.4-.2'}
G['caffeine']={
 'f':ell(9.4,13.4,5.4,7.8,32),
 'l2':'M12.8 7.2c-.6 2.6-2.6 3.4-3.6 5.8s-.8 4.4-3 6.4',
 's':'M18.8 1.6l-4.6 6.6h2.9l-1.1 5 5.3-6.8h-3.1z',
 'h':ell(6.4,13,.7,2.6,32)}
G['slowrel']={
 'f':circ(8.6,9,6.8),
 'l2':'M3.4 12.2L13.8 5.8',
 'h':'M3.8 7.4c.6-1.6 1.9-2.8 3.5-3.3-1.3.9-2.4 1.9-3.5 3.3z',
 's':circ(16.4,15.8,6.2),
 'c':circ(16.4,15.8,4.7),
 'l':'M16.4 12.8v3.2l2.2 1.4'}
G['chew']={
 'f':'M11 2.8a9 9 0 0 1 5.2 1.6 2.7 2.7 0 0 0 .6 4.2 2.7 2.7 0 0 0 2.4 3.6c.1 0 .5 0 .8-.1A9 9 0 1 1 11 2.8z',
 'c':circ(7.8,9.6,.95)+' '+circ(11.6,13.6,1.05)+' '+circ(7.4,15.2,.8)+' '+circ(12.2,7.6,.75),
 's':circ(20.2,4.6,1.1)+' '+circ(22,8.2,.75)+' '+circ(18.8,1.9,.65),
 'h':'M3.6 10c.6-2.4 2.2-4.3 4.4-5.3-1.7 1.4-3.1 3.1-4.4 5.3z'}
G['lutein']={
 'f':'M1.8 14.6C4.4 10.2 8 8.2 12 8.2s7.6 2 10.2 6.4C19.6 19 16 21 12 21s-7.6-2-10.2-6.4z',
 'c':circ(12,14.6,4.4),
 's':' '.join(leaf(pol((12,14.6),a,.8),pol((12,14.6),a,3.7),.75) for a in range(0,360,45))+' '+circ(12,14.6,1.3),
 'l':'M12 2v3.2 M6.2 3.4l1.5 2.9 M17.8 3.4l-1.5 2.9'}
# ---- pleť ----
SKIN='M1.8 12.4c2.2-.8 4.6-.9 7-.2 1 .3 1.6 1 1.7 2.1l.3 4.2c.1 1.4 2.3 1.4 2.4 0l.3-4.2c.1-1.1.7-1.8 1.7-2.1 2.4-.7 4.8-.6 7 .2V21a1.2 1.2 0 0 1-1.2 1.2H3A1.2 1.2 0 0 1 1.8 21z'
G['noclog']={'f':SKIN,'l2':'M3.4 16.6c1.6-.5 3.2-.5 4.8 0 M15.8 16.6c1.6-.5 3.2-.5 4.8 0 M4.2 19.4c1.4-.4 2.8-.4 4.2 0 M15.6 19.4c1.4-.4 2.8-.4 4.2 0',
 's':circ(12,5.6,4.6),'c':'M9.6 5.5l1-1 1 1 2.3-2.4 1 1-3.3 3.5z'}
G['pores']={'f':SKIN+' '+circ(12,9.4,1.5)+' '+circ(15.4,6.2,2)+' '+circ(9.6,4.6,2.5)+' '+circ(17.6,2.8,1.1),
 'h':circ(8.8,3.8,.7)+' '+circ(14.8,5.6,.55),
 'l2':'M3.4 16.6c1.6-.5 3.2-.5 4.8 0 M15.8 16.6c1.6-.5 3.2-.5 4.8 0 M4.2 19.4c1.4-.4 2.8-.4 4.2 0 M15.6 19.4c1.4-.4 2.8-.4 4.2 0',
 'l':'M20.6 6.6v2.4 M19.4 7.8h2.4 M4 5.6V8 M2.8 6.8h2.4'}
G['mirror']={
 'f':circ(12,8.8,7.6)+' M10.6 16h2.8l.7 5.4a1.2 1.2 0 0 1-1.2 1.4h-1.8a1.2 1.2 0 0 1-1.2-1.4z',
 'c':circ(12,8.8,5.8),
 's':star(12.4,8.6,4.2,.26)+' '+star(8.9,12,1.5,.3),
 'l':'M20.4 2.6l1.4-1 M21 6.2h1.6 M3.6 2.6l-1.4-1 M3 6.2H1.4'}
G['eyecare']={
 'f':'M2 8.4c2.8 3.6 6.2 5.2 10 5.2s7.2-1.6 10-5.2l-1.2-1C18.2 10.2 15.2 11.4 12 11.4S5.8 10.2 3.2 7.4z '+drop(12,15.6,6.8,4.8)+' '+drop(6.2,15,4.8,3.4)+' '+drop(17.8,15,4.8,3.4),
 'l':'M4.4 11.6l-1.6 2 M8 13.4l-.9 2.4 M16 13.4l.9 2.4 M19.6 11.6l1.6 2 M4 4.2c2.4-1.6 5-2.4 8-2.4s5.6.8 8 2.4',
 'h':ell(11.2,19.6,.45,.9)}
G['eyecare']['l']='M4.4 11.4l-1.5 1.6 M9 13.4l-.6 1.6 M15 13.4l.6 1.6 M19.6 11.4l1.5 1.6 M4 4.2c2.4-1.6 5-2.4 8-2.4s5.6.8 8 2.4'
G['mask']={
 'f':'M12 1.8c5 0 8 2.8 8 7.6 0 6.4-3.4 12.8-8 12.8S4 15.8 4 9.4c0-4.8 3-7.6 8-7.6z',
 'c':'M6 9.6c1.2-1.3 3-1.3 4.2 0-1.2 1.2-3 1.2-4.2 0z M13.8 9.6c1.2-1.3 3-1.3 4.2 0-1.2 1.2-3 1.2-4.2 0z M9.2 16.4c1.2-.8 1.9-.7 2.8-.2.9-.5 1.6-.6 2.8.2-.8 1.2-1.7 1.7-2.8 1.7s-2-.5-2.8-1.7z',
 'l2':'M12 10v3.6h1 M7 5.4c1.4-1.1 3-1.6 5-1.6',
 'h':'M5.4 11.6c.3 2.8 1.2 5.2 2.6 7.2-.4.2-.7 0-1-.4-1.2-1.9-1.9-4-2.1-6.4 0-.5.4-.7.5-.4z'}
G['cotton']={
 'f':circ(10,13.4,8)+' '+circ(19,5.4,2.6)+' '+circ(14.8,2.9,1.4)+' '+circ(21.2,10.4,1.3),
 'c':ring(10,13.4,6.5,5.9)+' '+' '.join(circ(*pol((10,13.4),a,r),.5) for r,st,o in((1.4,120,0),(3.6,60,20)) for a in range(o,360+o,st)),
 'h':circ(18.2,4.6,.7)+' M3.4 11.2c.8-2 2.2-3.6 4.1-4.5-1.6 1.2-2.9 2.6-4.1 4.5z'}
G['vitB3']={'f':'M12 2.4a9.6 9.6 0 1 1 0 19.2a9.6 9.6 0 1 1 0 -19.2z','s':'M12 2.4a9.6 9.6 0 1 1 0 19.2a9.6 9.6 0 1 1 0 -19.2z M12 3.8a8.2 8.2 0 1 0 0 16.4a8.2 8.2 0 1 0 0 -16.4z','h':'M5 9.4c.9-2.4 2.8-4.2 5.2-4.9-1.9 1.2-3.6 2.9-5.2 4.9z','t':'B3'}
# ---- domácnost ----
G['grease']={
 'f':drop(10,2.4,19,13.6),
 'c':rotrect(10.4,14.6,18,2.6,-32,1.2),
 's':star(19,6.2,4,.26),
 'h':'M5.2 13.6c.3-2 1.2-3.9 2.6-5.8-.6 2-1.1 3.9-1.4 5.8-.2.5-1.1.5-1.2 0z',
 'l':'M18.6 19.8h3 M17.4 22h3'}
G['washtub']={
 'f':'M2 6.2l1.9-.5c1 1.8 2.6 1.8 3.7.5 1-1.3 2.2-1.3 3.2 0 1 1.4 2.6 1.4 3.7 0 1-1.3 2.2-1.3 3.2 0 .9 1.2 1.9 1 2.5-.5l1.8.5-2.4 13.4a1.6 1.6 0 0 1-1.6 1.4H6a1.6 1.6 0 0 1-1.6-1.4z',
 'h':'M4.6 9l1.5 8.6c.1.5.8.4.7-.1L5.5 8.8z','t':'15°'}
G['enzyme']={ # zámek a klíč: enzym se zářezem rozpůlí šestiúhelník (nečistotu)
 'f':'M2.8 14.6C2.8 11.2 5 9.4 7.6 9.4H8.6V12.2L12 14.3L15.4 12.2V9.4H16.4C19 9.4 21.2 11.2 21.2 14.6C21.2 18.8 17.2 21.4 12 21.4S2.8 18.8 2.8 14.6z',
 's':'M11.2 2.3L8.3 4V7.7L11.2 9.4z M12.8 2.3L15.7 4V7.7L12.8 9.4z',
 'c':circ(7.4,16.4,.8)+' '+circ(11,18.2,.8)+' '+circ(15.6,16.8,.8),
 'h':'M4 14.2c.2-2 1.4-3.2 3.2-3.5-1.4 .8-2.4 1.9-3.2 3.5z'}
G['squeegee']={
 'f':rotrect(13.4,8.2,15.4,3,45,.8),
 's':rotrect(7.6,14,11,2.4,-45,1.1),
 'c':rotrect(14.9,6.7,13,.9,45,.4),
 'l':'M15 17.6l4.6-4.6 M17.4 20l3.6-3.6',
 'h':star(4.8,5.4,3.4,.26)}
G['squeegee']['s']+=' '+star(5,5.4,3.6,.26); G['squeegee'].pop('h')
G['measure']={
 'f':'M4.2 8.4h12.4l-1.2 12a1.6 1.6 0 0 1-1.6 1.4H7a1.6 1.6 0 0 1-1.6-1.4z M16.4 10.2h2.4a2.6 2.6 0 0 1 2.4 3.4l-1 3a2.6 2.6 0 0 1-2.4 1.7h-2.2l.2-1.9h1.9a.9.9 0 0 0 .9-.6l.9-2.8a.7.7 0 0 0-.7-1h-2.6z M3.4 6.6h14v2H3.4z',
 'l2':'M6.4 12h3.4 M6.7 14.8h2.2 M7 17.6h3.2',
 's':drop(10.4,.4,5.2,3.4)}

# ---- opravy po 1. náhledu ----
def hole(x,y,r): return 'M%s %sa%s %s 0 1 0 0 %sa%s %s 0 1 0 0 -%sz'%(f(x),f(y-r),f(r),f(r),f(2*r),f(r),f(r),f(2*r))
G['pomegranate']={ # okno jako otvor, v něm zrnka
 'f':circ(12,14,8.2)+' '+hole(12,14.4,5.2)+' M9 6.8L7.4 1.8l2.9 1.6L12 1.2l1.7 2.2 2.9-1.6L15 6.8z '+' '.join(drop(x,y,3,2.2) for x,y in((12,10),(9.2,11.6),(14.8,11.6),(12,13.5),(9.4,15.1),(14.6,15.1),(12,16.8))),
 'h':'M5 12.4c.5-1.9 1.5-3.3 3-4.3-1 1.4-1.7 2.9-2 4.5-.2.4-.9.3-1-.2z'}
G['mirror']={
 'f':circ(12,8.8,7.6)+' '+hole(12,8.8,5.9)+' M10.6 16h2.8l.7 5.4a1.2 1.2 0 0 1-1.2 1.4h-1.8a1.2 1.2 0 0 1-1.2-1.4z '+star(12.5,8.2,4.6,.27)+' '+star(8.9,12,1.7,.3),
 'l':'M20.4 2.6l1.4-1 M21 6.2h1.6 M3.6 2.6l-1.4-1 M3 6.2H1.4'}
G['lutein']={
 'f':'M1.8 14.6C4.4 10.2 8 8.2 12 8.2s7.6 2 10.2 6.4C19.6 19 16 21 12 21s-7.6-2-10.2-6.4z '+hole(12,14.6,4.7),
 's':' '.join(leaf(pol((12,14.6),a,.9),pol((12,14.6),a,4.1),.85) for a in range(0,360,45))+' '+circ(12,14.6,1.4),
 'l':'M12 2v3.2 M6.2 3.4l1.5 2.9 M17.8 3.4l-1.5 2.9'}
G['splitend']={ # dva prameny, konečky roztřepené do vidličky
 'f':band(bez((6,2),(9.6,6),(4.6,9.6),(7.4,14.4)),1.35,lambda t:.75+.25*(1-t))+' '+band(bez((14,2),(17.6,6),(12.6,9.6),(15.4,14.4)),1.35,lambda t:.75+.25*(1-t))+' '
   +' '.join(leaf((x,13.2),(x+dx,y),.95) for x,dx,y in((7.4,-4.6,20.4),(7.4,-.6,22),(7.4,3.6,20),(15.4,-3.2,20.4),(15.4,.8,22),(15.4,5,20))),
 'h':band(bez((6,2),(9.6,6),(4.6,9.6),(7.4,14.4))[1:7],.3)+' '+band(bez((14,2),(17.6,6),(12.6,9.6),(15.4,14.4))[1:7],.3)}
G['volume']={ # jemné prameny, které se zvedají; pírko = lehkost
 'f':'M19.6 2.2C12.6 2.6 7.6 6.4 6.2 12.6l-.6 4.6 4.4-.6c6.2-1.2 9.4-6.4 9.6-14.4z',
 'l':'M3.6 21.6C6.6 14.6 11 9.6 16 5.8',
 'l2':'M9.4 13.4l.2-4.4 M12 10.6l.6-4.6 M9 14.2l4.6.2 M11.8 11.2l4.8-.2',
 'h':'M8.2 9.6c1-2 2.5-3.6 4.4-4.7-1.5 1.5-2.7 3.1-3.7 5-.3.4-.9.2-.7-.3z',
 's':star(19.2,16.2,3.4,.27)+' '+star(14.4,20,2,.28)}
G['squeegee']={ # stěrka na okna
 'f':rr(3.4,3.2,17.2,3.6,1.2)+' M9.8 6.6h4.4l-.9 4h-2.6z '+rr(10.4,10.2,3.2,11.8,1.5),
 's':rr(2.8,1.8,18.4,2,.8),
 'h':rr(5,4.2,12,.8,.4)+' '+rr(11.2,11.8,.8,7.6,.4),
 'l':'M4.6 10v5 M7.4 10v3 M19.4 10v5 M16.6 10v3'}
G['squeegee']['s']+=' '+star(19,19,3.2,.27)+' '+star(5,19.6,2.2,.28)
G['family']={
 'f':circ(6,5.2,2.8)+' M2 19.8v-5.4C2 10.8 3.8 9 6 9c1.3 0 2.4.6 3.1 1.7-1.2 1-1.7 2.2-1.5 3.6C6.2 15.4 5.7 17 5.7 19v.8z '
     +circ(18,5.2,2.8)+' M22 19.8v-5.4c0-3.6-1.8-5.4-4-5.4-1.3 0-2.4.6-3.1 1.7 1.2 1 1.7 2.2 1.5 3.6 1.4 1.1 1.9 2.7 1.9 4.7v.8z',
 's':circ(12,13.4,2.3)+' M7.6 22v-1.8c0-2.4 1.8-3.8 4.4-3.8s4.4 1.4 4.4 3.8V22z',
 'h':circ(5.1,4.3,.7)+' '+circ(17.1,4.3,.7)}
G['amino']={
 'f':circ(5,17.6,3)+' '+circ(12,12.6,2.6)+' '+circ(19,17.6,3)+' '+circ(12,4.6,3),
 'l':line((7.5,15.9),(9.8,14.2))+' '+line((14.2,14.2),(16.5,15.9))+' M11.3 7.6v2.4 M12.7 7.6v2.4',
 'h':' '.join(circ(x-1,y-1,.75) for x,y in((5,17.6),(19,17.6),(12,4.6)))+' '+circ(11.2,11.8,.6)}
G['rollon']['l']='M16.2 10.8l6-6.4'

G['splitend']={ # prameny a náplast = obnova poškozených vlasů
 'f':' '.join(band(wave(x,1.5),1.2,lambda t:.35+.65*math.sin(math.pi*min(max(t,.02),.98))**.5) for x in(5.2,9.6,14,18.4)),
 's':rotrect(12,12.4,17.4,6.4,-32,3.1),
 'c':rotrect(12,12.4,5.2,5.0,-32,.5)+' '+' '.join(circ(12+d*math.cos(math.radians(-32))-m*math.sin(math.radians(-32)),12.4+d*math.sin(math.radians(-32))+m*math.cos(math.radians(-32)),.5) for d in(-6.3,-4.6,4.6,6.3) for m in(-1.2,1.2)),
 'h':rotrect(11.2,10.6,12,.5,-32,.2)}
G.pop('volume')
json.dump(G,open('v37-glyfy.json','w'),ensure_ascii=False)
I=[
['vl_barv','tint','Na barvené vlasy','Na farbené vlasy','Vhodné i na barvené vlasy.','Vhodné aj na farbené vlasy.'],
['vl_posk','splitend','Na poškozené vlasy','Na poškodené vlasy','Pro suché a poškozené vlasy.','Pre suché a poškodené vlasy.'],
['vl_krep','smooth','Proti krepatění','Proti krepovateniu','Vlasy uhlazuje a omezuje krepatění.','Vlasy uhládza a obmedzuje krepovatenie.'],
['vl_mast','oilhair','Na mastné vlasy','Na mastné vlasy','Pro mastné vlasy a vlasovou pokožku.','Pre mastné vlasy a pokožku hlavy.'],
['vl_jemne','feather','Na jemné vlasy','Na jemné vlasy','Pro jemné, lámavé a řídnoucí vlasy.','Pre jemné, lámavé a rednúce vlasy.'],
['vl_lupy','comb','Proti lupům','Proti lupinám','Pomáhá předcházet lupům.','Pomáha predchádzať lupinám.'],
['vl_teplo','dryer','Tepelná ochrana','Tepelná ochrana','Chrání vlasy před teplem při foukání a žehlení.','Chráni vlasy pred teplom pri fénovaní a žehlení.'],
['s_slunec','sunflower','Slunečnice','Slnečnica','Obsahuje slunečnici.','Obsahuje slnečnicu.'],
['s_zensen','ginseng','Ženšen','Ženšen','Obsahuje sibiřský ženšen.','Obsahuje sibírsky ženšen.'],
['p_rodina','family','Pro celou rodinu','Pre celú rodinu','Vhodné pro celou rodinu.','Vhodné pre celú rodinu.'],
['antiper','rollon','Proti pocení','Proti poteniu','Chrání před pocením a zápachem.','Chráni pred potením a zápachom.'],
['s_cica','centella','Pupečník asijský','Pupočník ázijský','Obsahuje pupečník asijský (cica).','Obsahuje pupočník ázijský (cica).'],
['s_chia','chia','Chia semínka','Chia semienka','Obsahuje olej nebo výtažek z chia semínek.','Obsahuje olej alebo výťažok z chia semienok.'],
['s_bambus','bamboo','Bambus','Bambus','Obsahuje bambus.','Obsahuje bambus.'],
['peeling','scrub','Peeling','Peeling','Odstraňuje odumřelé buňky pokožky.','Odstraňuje odumreté bunky pokožky.'],
['prebio','prebiotic','Prebiotika','Prebiotiká','Obsahuje prebiotika.','Obsahuje prebiotiká.'],
['fluorid','fluoride','S fluoridem','S fluoridom','Obsahuje fluorid.','Obsahuje fluorid.'],
['plak','plaque','Proti zubnímu plaku','Proti zubnému povlaku','Pomáhá odstraňovat zubní plak.','Pomáha odstraňovať zubný povlak.'],
['dech','breath','Svěží dech','Svieži dych','Zanechává svěží dech.','Zanecháva svieži dych.'],
['s_acer','acerola','Acerola','Acerola','Obsahuje acerolu.','Obsahuje acerolu.'],
['s_cesnek','garlic','Česnek','Cesnak','Obsahuje česnek.','Obsahuje cesnak.'],
['s_ginkgo','ginkgo','Ginkgo','Ginkgo','Obsahuje jinan dvoulaločný (Ginkgo biloba).','Obsahuje ginko dvojlaločné (Ginkgo biloba).'],
['s_ostrop','thistle','Ostropestřec','Pestrec mariánsky','Obsahuje ostropestřec mariánský.','Obsahuje pestrec mariánsky.'],
['s_sawpal','sawpalm','Saw palmetto','Saw palmetto','Obsahuje extrakt ze Saw palmetto (Serenoa repens).','Obsahuje extrakt zo Saw palmetto (Serenoa repens).'],
['s_kopriv','nettle','Kopřiva','Žihľava','Obsahuje kopřivu.','Obsahuje žihľavu.'],
['s_rozch','rhodiola','Rozchodnice','Rozchodnica','Obsahuje rozchodnici růžovou.','Obsahuje rozchodnicu ružovú.'],
['s_kadid','boswellia','Kadidlovník','Kadidlovník','Obsahuje extrakt z kadidlovníku.','Obsahuje extrakt z kadidlovníka.'],
['s_spirul','spirulina','Spirulina','Spirulina','Obsahuje spirulinu.','Obsahuje spirulinu.'],
['s_soja','soy','Sója','Sója','Obsahuje sóju.','Obsahuje sóju.'],
['s_granat','pomegranate','Granátové jablko','Granátové jablko','Obsahuje granátové jablko.','Obsahuje granátové jablko.'],
['s_rybiz','currant','Černý rybíz','Čierne ríbezle','Obsahuje černý rybíz.','Obsahuje čierne ríbezle.'],
['s_aronie','umbel','Arónie','Arónia','Obsahuje arónii.','Obsahuje aróniu.'],
['s_bez','umbel','Černý bez','Baza čierna','Obsahuje černý bez.','Obsahuje bazu čiernu.'],
['s_svetl','oilDrop','Světlicový olej','Požltový olej','Obsahuje kyselinu linolovou ze světlicového oleje.','Obsahuje kyselinu linolovú z požltového oleja.'],
['bakter','lacto','Mléčné bakterie','Mliečne baktérie','Obsahuje bakterie produkující kyselinu mléčnou.','Obsahuje baktérie produkujúce kyselinu mliečnu.'],
['bilkov','shaker','Vysoký obsah bílkovin','Vysoký obsah bielkovín','S vysokým obsahem bílkovin.','S vysokým obsahom bielkovín.'],
['kreatin','power','Kreatin','Kreatín','Obsahuje kreatin monohydrát.','Obsahuje kreatín monohydrát.'],
['amino','amino','Aminokyseliny','Aminokyseliny','Obsahuje volné aminokyseliny.','Obsahuje voľné aminokyseliny.'],
['elektro','electro','Elektrolyty','Elektrolyty','Obsahuje elektrolyty.','Obsahuje elektrolyty.'],
['kofein','caffeine','Kofein','Kofeín','Obsahuje kofein.','Obsahuje kofeín.'],
['postup','slowrel','Postupné uvolňování','Postupné uvoľňovanie','Uvolňuje se postupně po dobu 8 hodin.','Uvoľňuje sa postupne počas 8 hodín.'],
['f_zvyk','chew','Žvýkací tablety','Žuvacie tablety','Tablety určené ke žvýkání.','Tablety určené na žuvanie.'],
['s_lutein','lutein','Lutein','Luteín','Obsahuje lutein.','Obsahuje luteín.'],
['nekom','noclog','Neucpává póry','Neupcháva póry','Nekomedogenní – neucpává póry.','Nekomedogénne – neupcháva póry.'],
['pory','pores','Čistí póry','Čistí póry','Pomáhá pročistit póry.','Pomáha prečistiť póry.'],
['u_rozj','mirror','Rozjasňující','Rozjasňujúci','Pleť působí jasnější a sjednocenější.','Pleť pôsobí jasnejšie a zjednotenejšie.'],
['d_okoli','eyecare','Oční péče','Očná starostlivosť','Péče o okolí očí.','Starostlivosť o okolie očí.'],
['d_maska','mask','Pleťová maska','Pleťová maska','Maska na obličej.','Maska na tvár.'],
['d_cist','cotton','Čištění pleti','Čistenie pleti','Pro čištění a odlíčení pleti.','Na čistenie a odlíčenie pleti.'],
['s_niacin','vitB3','Niacinamid','Niacínamid','Obsahuje niacinamid (vitamin B3).','Obsahuje niacínamid (vitamín B3).'],
['d_noc','moon','Noční péče','Nočná starostlivosť','Pro večerní a noční péči.','Na večernú a nočnú starostlivosť.'],
['vodeod','dropShield','Voděodolný','Vodeodolný','Voděodolné složení.','Vodeodolné zloženie.'],
['mastnot','grease','Na mastnotu','Na mastnotu','Rozpouští mastnotu a připečené zbytky.','Rozpúšťa mastnotu a pripečené zvyšky.'],
['od15','washtub','Pere od 15 °C','Perie od 15 °C','Pere účinně už od 15 °C.','Perie účinne už od 15 °C.'],
['enzymy','enzyme','Enzymy','Enzýmy','Enzymy rozkládají skvrny a nečistoty.','Enzýmy rozkladajú škvrny a nečistoty.'],
['bezsmouh','squeegee','Beze šmouh','Bez šmúh','Nezanechává šmouhy.','Nezanecháva šmuhy.'],
['davkov','measure','Přesné dávkování','Presné dávkovanie','Usnadňuje přesné dávkování.','Uľahčuje presné dávkovanie.'],
]
json.dump(I,open('v37-ikony.json','w'),ensure_ascii=False)
print(len(G),len(I),sum(len(json.dumps(g)) for g in G.values()))
