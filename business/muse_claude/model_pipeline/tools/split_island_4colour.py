import sys
sys.path[:0]=["/home/claude/etsy/business/muse_claude/model_pipeline/tools"]
from pathlib import Path
import trimesh, numpy as np, manifold3d as m3, bambu_slice as bs, zipfile, re
Q=Path("/home/claude/etsy/business/muse_claude/makerworld_queue/contour_island_map_tile")
t=trimesh.load(Q/"contour_island.stl")
M=m3.Manifold(m3.Mesh(vert_properties=t.vertices.astype('float32'),tri_verts=t.faces.astype('uint32')))
cuts=[0.0,3.05,5.05,12.05,40.0]
names=[("sea","#4A90C2"),("shore","#E8D9B0"),("forest","#6FA35A"),("snow","#FFFFFF")]
parts=[];tot=0
for (n,c),z0,z1 in zip(names,cuts[:-1],cuts[1:]):
    slab=m3.Manifold.cube((160,160,z1-z0)).translate((-80,-80,z0))
    p=M^slab; mm=p.to_mesh()
    tm=trimesh.Trimesh(np.asarray(mm.vert_properties)[:,:3],np.asarray(mm.tri_verts))
    f=Path(f"island_{n}.stl"); tm.export(f); parts.append((f,c)); tot+=p.volume()
    print(n,c,round(p.volume(),1),tm.is_watertight,tm.bounds[:,2].round(2).tolist(), 'bodies',len(tm.split(only_watertight=False)))
print('sum',round(tot,1),'whole',round(t.volume,1))
ms=[m3.Manifold(m3.Mesh(vert_properties=trimesh.load(f).vertices.astype('float32'),tri_verts=trimesh.load(f).faces.astype('uint32'))) for f,_ in parts]
print('max pair overlap',max((ms[i]^ms[j]).volume() for i in range(4) for j in range(i+1,4)))
print(bs.build_bambu_3mf([parts],Path("contour_island_4colour.3mf")))
z=zipfile.ZipFile("contour_island_4colour.3mf"); print(z.namelist())
print(re.findall(r'<part id="\d+"[^>]*>.*?extruder" value="\d"',z.read("Metadata/model_settings.config").decode(),re.S)[:4])
