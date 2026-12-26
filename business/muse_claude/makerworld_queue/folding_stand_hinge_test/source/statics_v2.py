# Fixed layout: kickstand hinged near the TOP of the holder, folds DOWN; separate fold-out shelf.
import math, json
th=math.radians(70); c,s=math.cos(th),math.sin(th); U=(c,s); N=(-s,c)
T=5.2; yk=149.0; y_s=38.0; Ls=yk-4.4   # 160 mm folded length
P=(yk*c+T/2*N[0]*0, yk*s)                     # hinge on the plate mid-line (plate centre ~ T/2 above the face line ignored)
h=P[1]; dx=math.sqrt(Ls**2-h**2); F=(P[0]+dx,0.0)
print('hinge at %.1f,%.1f  leg %.1f  foot %.1f mm behind the holder foot, leg %.1f deg from vertical'%(P[0],P[1],Ls,F[0],math.degrees(math.atan2(dx,h))))
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
phones={'small 141 g':(64,131.5,7.65,141),'large 227 g':(77.6,163,8.25,227),'large in case 300 g':(82,167,13,300)}
out=[]
for name,(w,ht,t,g) in phones.items():
  for land in (False,True):
    H=w if land else ht; W=g*9.81e-3; s0=y_s+T/2
    com=((s0+H/2)*c+(T/2+t/2)*N[0], (s0+H/2)*s+(T/2+t/2)*N[1])
    def res(tap):
      pt=com; Ft=(-tap*N[0],-tap*N[1])
      NF=(W*com[0]-cross(pt,Ft))/F[0]; NA=W-Ft[1]-NF

      M=cross((F[0]-P[0],F[1]-P[1]),(0,NF))   # + = pushes the leg away from the holder, into the stop
      return NF,NA,M
    lo,hi=0,50
    for _ in range(60):
      m=(lo+hi)/2
      if res(m)[1]>0: lo=m
      else: hi=m
    NF,NA,M=res(0); NF1,NA1,M1=res(1.0)
    shelf=W*s; Ms=shelf*(T/2+t/2)
    out.append(dict(phone=name,pose='side' if land else 'upright',tip_push_centre_N=round(lo,2),
       leg_torque_into_stop_Nmm=round(M,1),leg_torque_1N_tap=round(M1,1),shelf_load_N=round(shelf,2),shelf_torque_into_stop_Nmm=round(Ms,1)))
for o in out: print(o)
json.dump(out,open('statics_v2.json','w'),indent=1)
