"""Load STL / 3MF model files into named parts (pure Python + numpy).

A 3MF can hold several objects (build items) and each object can hold several
parts: PrusaSlicer/Bambu "volumes" (triangle ranges in Metadata/Slic3r_PE_model.config)
or components. Each part comes out as its own binary STL so Blender can import it,
with its object name, part name and extruder number (used to pick a color).
"""
import io, os, re, struct, zipfile, json
import xml.etree.ElementTree as ET
import numpy as np

NS = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}


def _mat(t):
    if not t:
        return np.eye(4)
    v = [float(x) for x in t.split()]
    m = np.eye(4)
    m[:3, :3] = np.array(v[:9]).reshape(3, 3).T  # 3MF is row-vector: p' = p*M
    m[:3, 3] = v[9:12]
    return m


def write_stl(path, verts, tris):
    v = verts[tris]  # (n,3,3)
    n = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])
    ln = np.linalg.norm(n, axis=1, keepdims=True); ln[ln == 0] = 1
    n = n / ln
    rec = np.zeros(len(tris), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"] = n; rec["v"] = v
    with open(path, "wb") as f:
        f.write(b"obc_video_pipeline".ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        f.write(rec.tobytes())


def _parse_mesh(obj):
    mesh = obj.find("m:mesh", NS)
    if mesh is None:
        return None
    vs = mesh.find("m:vertices", NS); ts = mesh.find("m:triangles", NS)
    verts = np.array([[float(e.get("x")), float(e.get("y")), float(e.get("z"))] for e in vs], dtype=np.float64)
    tris = np.array([[int(e.get("v1")), int(e.get("v2")), int(e.get("v3"))] for e in ts], dtype=np.int64)
    return verts, tris


def load_3mf(path):
    """Return list of dicts: object, part, extruder, verts(N,3), tris(M,3) in build coordinates."""
    z = zipfile.ZipFile(path)
    names = z.namelist()
    root_name = next((n for n in names if n.lower() == "3d/3dmodel.model"), None)
    models = {}

    def get_model(p):
        p = p.lstrip("/")
        if p not in models:
            models[p] = ET.fromstring(z.read(p))
        return models[p]

    # volume (part) metadata, PrusaSlicer style
    vol_cfg = {}
    if "Metadata/Slic3r_PE_model.config" in names:
        r = ET.fromstring(z.read("Metadata/Slic3r_PE_model.config"))
        for o in r.findall("object"):
            oid = o.get("id"); oname = None; vols = []
            for md in o.findall("metadata"):
                if md.get("key") == "name": oname = md.get("value")
            for v in o.findall("volume"):
                d = {"first": int(v.get("firstid")), "last": int(v.get("lastid"))}
                for md in v.findall("metadata"):
                    d[md.get("key")] = md.get("value")
                vols.append(d)
            vol_cfg[oid] = (oname, vols)
    # Bambu style object/part names
    bambu = {}
    if "Metadata/model_settings.config" in names:
        r = ET.fromstring(z.read("Metadata/model_settings.config"))
        for o in r.findall("object"):
            d = {"parts": {}}
            for md in o.findall("metadata"):
                d[md.get("key")] = md.get("value")
            for p in o.findall("part"):
                pd = {}
                for md in p.findall("metadata"):
                    pd[md.get("key")] = md.get("value")
                d["parts"][p.get("id")] = pd
            bambu[o.get("id")] = d

    out = []
    root = get_model(root_name)

    def find_obj(model, oid):
        for o in model.find("m:resources", NS).findall("m:object", NS):
            if o.get("id") == oid:
                return o
        raise KeyError(oid)

    def emit(model, model_path, oid, M, top_id, comp_index=None):
        o = find_obj(model, oid)
        m = _parse_mesh(o)
        if m is not None:
            verts, tris = m
            vh = np.c_[verts, np.ones(len(verts))] @ M.T
            verts = vh[:, :3]
            b = bambu.get(top_id, {})
            oname = b.get("name") or o.get("name") or f"object{top_id}"
            if top_id in vol_cfg and model_path == root_name:
                oname = vol_cfg[top_id][0] or oname
                for v in vol_cfg[top_id][1]:
                    t = tris[v["first"]:v["last"] + 1]
                    out.append(dict(object=oname, part=v.get("name", oname), extruder=int(v.get("extruder", 1) or 1), verts=verts, tris=t))
            else:
                pd = b.get("parts", {}).get(str(comp_index), {}) if comp_index is not None else {}
                out.append(dict(object=oname, part=pd.get("name") or o.get("name") or oname,
                                extruder=int(pd.get("extruder") or b.get("extruder") or 1), verts=verts, tris=tris))
        comps = o.find("m:components", NS)
        if comps is not None:
            for i, c in enumerate(comps.findall("m:component", NS)):
                p = c.get("{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path")
                sub_model, sub_path = (get_model(p), p.lstrip("/")) if p else (model, model_path)
                pid = c.get("{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}UUID")
                # Bambu numbers parts by component object id
                emit(sub_model, sub_path, c.get("objectid"), M @ _mat(c.get("transform")), top_id, comp_index=c.get("objectid"))

    for item in root.find("m:build", NS).findall("m:item", NS):
        oid = item.get("objectid")
        emit(root, root_name, oid, _mat(item.get("transform")), oid)
    return out


def explode_to_stls(path, outdir):
    """Write one STL per part. Returns a manifest list (object, part, extruder, file)."""
    os.makedirs(outdir, exist_ok=True)
    man = []
    if path.lower().endswith(".stl"):
        man.append(dict(object=os.path.splitext(os.path.basename(path))[0], part=os.path.splitext(os.path.basename(path))[0], extruder=1, file=os.path.abspath(path)))
        return man
    for i, p in enumerate(load_3mf(path)):
        # compact: keep only used vertices
        used = np.unique(p["tris"])
        remap = -np.ones(len(p["verts"]), dtype=np.int64); remap[used] = np.arange(len(used))
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", f"{p['object']}__{p['part']}")
        f = os.path.join(outdir, f"{i:02d}_{safe}.stl")
        write_stl(f, p["verts"][used], remap[p["tris"]])
        man.append(dict(object=p["object"], part=p["part"], extruder=p["extruder"], file=os.path.abspath(f)))
    with open(os.path.join(outdir, "parts.json"), "w") as fh:
        json.dump(man, fh, indent=1)
    return man


if __name__ == "__main__":
    import sys
    for m in explode_to_stls(sys.argv[1], sys.argv[2]):
        print(m)
