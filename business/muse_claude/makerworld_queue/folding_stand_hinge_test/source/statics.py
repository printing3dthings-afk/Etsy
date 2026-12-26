import math, json
th=math.radians(70); c,s=math.cos(th),math.sin(th)
U=(c,s); N=(-s,c)
yh=36.0; T=5.2; Ls=yh*math.tan(th)
P=(yh*c, yh*s+T/2)
F=(P[0]-Ls*N[0], P[1]-Ls*N[1])
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
phones={'small 141 g':(64,131.5,7.65,141),'large 227 g':(77.6,163,8.25,227),'large in case 300 g':(82,167,13,300)}
rows=[]
for name,(w,h,t,g) in phones.items():
  for land in (False,True):
    H=w if land else h; W=g*9.81e-3
    for tap in (0.0,1.0,3.0):
      s0=yh+2.6
      top=((s0+H)*c+(T+t)*N[0], (s0+H)*s+(T+t)*N[1]+T/2)
      com=((s0+H/2)*c+(T+t/2)*N[0], (s0+H/2)*s+(T+t/2)*N[1]+T/2)
      # phone equilibrium: face force a*N, shelf force b*U, weight (0,-W), tap (+tap,0) i.e. pushed back
      # a*N + b*U + (tap,-W) = 0  ->  -a s + b c = -tap ; a c + b s = W
      b=W*s - tap*c ; a=W*c + tap*s
      # whole stand: frictionless strut foot, holder foot takes the horizontal tap; moments about holder foot (0,0)
      NF=(W*com[0] + tap*top[1])/F[0]
      hs=2.6+t/2
      Mshelf=hs*b            # shelf force -bU at P+hs*N gives +hs*b
      MF=cross((F[0]-P[0],F[1]-P[1]),(0,NF))
      M=Mshelf+MF
      tipping = NF<0 or NF>W+0  # NF > W means holder foot lifts
      rows.append(dict(phone=name,pose='side' if land else 'upright',tap_N=tap,fold_torque_Nmm=round(M,1),
                       strut_foot_N=round(NF,2),holder_foot_N=round(W-NF,2),shelf_N=round(b,2)))
for r in rows: print(r)
print('strut %.1f mm, foot %.1f behind'%(Ls,F[0]))
json.dump(rows,open('statics.json','w'),indent=1)
