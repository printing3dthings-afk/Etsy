import math, json
th=math.radians(70); c,s=math.cos(th),math.sin(th)
U=(c,s); N=(-s,c)
yh=36.0; T=5.2; Ls=yh*math.tan(th)
P=(yh*c, yh*s+T/2); F=(P[0]-Ls*N[0], P[1]-Ls*N[1])
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
phones={'small 141 g':(64,131.5,7.65,141),'large 227 g':(77.6,163,8.25,227),'large in case 300 g':(82,167,13,300)}
rows=[]
def solve(w,h,t,g,land,tap,at_top=True):
    H=w if land else h; W=g*9.81e-3; s0=yh+2.6
    sp = s0+H-5 if at_top else s0+H/2           # tap 5 mm below the top edge
    pt=(sp*c+(T+t)*N[0], sp*s+(T+t)*N[1]+T/2)
    com=((s0+H/2)*c+(T+t/2)*N[0], (s0+H/2)*s+(T+t/2)*N[1]+T/2)
    Ft=(-tap*N[0], -tap*N[1])                    # finger pushes into the screen
    # phone: a*N + b*U + (0,-W) + Ft = 0
    rx=-(Ft[0]); rz=-(Ft[1]-W)                   # a*N+b*U = (rx,rz)
    a= -s*rx + c*rz ; b= c*rx + s*rz
    # stand + phone: frictionless strut foot; moments about holder foot
    NF=(W*com[0] - cross(pt,Ft))/F[0]
    NA=W - Ft[1] - NF
    hs=2.6+t/2
    M=hs*b + cross((F[0]-P[0],F[1]-P[1]),(0,NF))
    return dict(fold_torque_Nmm=round(M,1),strut_foot_N=round(NF,2),holder_foot_N=round(NA,2),shelf_N=round(b,2))
for name,(w,h,t,g) in phones.items():
  for land in (False,True):
    for tap in (0.0,1.0,3.0):
      r=solve(w,h,t,g,land,tap); r.update(phone=name,pose='side' if land else 'upright',tap_N=tap); rows.append(r); print(r)
# tap force that lifts the holder foot (tips backward)
for name,(w,h,t,g) in phones.items():
  for land in (False,True):
    lo,hi=0,50
    for _ in range(60):
      m=(lo+hi)/2
      if solve(w,h,t,g,land,m)['holder_foot_N']>0: lo=m
      else: hi=m
    print('%s %s tips back at a %.1f N tap near the top'%(name,'side' if land else 'upright',lo))
json.dump(rows,open('statics.json','w'),indent=1)
print('--- push at the phone centre (the hold-test rule) ---')
for name,(w,h,t,g) in phones.items():
  for land in (False,True):
    lo,hi=0,50
    for _ in range(60):
      m=(lo+hi)/2
      if solve(w,h,t,g,land,m,at_top=False)['holder_foot_N']>0: lo=m
      else: hi=m
    r=solve(w,h,t,g,land,1.0,at_top=False)
    print('%s %s tips at %.1f N at the centre; fold torque with 1 N there %.0f N*mm'%(name,'side' if land else 'upright',lo,r['fold_torque_Nmm']))
