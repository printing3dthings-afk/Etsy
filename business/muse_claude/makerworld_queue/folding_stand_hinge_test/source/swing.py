from coupon import *
import json
p = build(); fr, kick, fork = p['frame'], p['kick'], p['fork']
h = P['T'] / 2
def rot(m, yc, ang):
    return m.translate((0, -yc, -h)).rotate((ang, 0, 0)).translate((0, yc, h))
res = {'kick': [], 'fork': []}
for a in [0, 0.5, 1, 2, 3, 5, 8, 12, 16, 20, 24, 28, 30, 31, 32, 33, 33.5, 34, 34.5, 35, 36, 37]:
    k = rot(kick, P['y_k'], a); v = (k ^ fr).volume(); vf = (k ^ fork).volume()
    res['kick'].append((a, round(v, 3), round(vf, 3)))
for a in [0, 0.5, 1, 2, 3, 5, 10, 20, 40, 60, 80, 85, 88, 89, 90, 90.5, 91, 92, 95]:
    f = rot(fork, P['y_s'], a); v = (f ^ fr).volume(); vk = (f ^ kick).volume()
    res['fork'].append((a, round(v, 3), round(vk, 3)))
for k, rows in res.items():
    print(k); [print('  %5.1f deg  hits frame %.3f mm3  hits other %.3f' % r) for r in rows]
json.dump(res, open('out/swing.json', 'w'), indent=1)
