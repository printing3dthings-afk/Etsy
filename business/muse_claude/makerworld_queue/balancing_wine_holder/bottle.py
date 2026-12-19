"""Bottle model and balance maths for the balancing wine holder.

Sourced (named in FACTS.md):
  - height 11.758 in = 298.7 mm, diameter 2.99 in = 75.9 mm, neck width 30 mm,
    listed weight 1.127 lb = 511 g: The Cary Company, 750 ml clear Bordeaux bottle (30 mm finish)
  - full 750 ml still wine about 1.15-1.3 kg: Vinovest, "How much does a bottle of wine weigh"
  - holder idea and that the user balances it by sliding the neck in or out; CG is near-horizontal only:
    github jte0419/Magic_Wine_Bottle_Holder README
Assumed (our estimate, NOT from a source): the profile below (body to 200 mm, shoulder to 225 mm,
neck to the top), glass mass spread evenly over the outer surface, a 6 mm base, 750 ml of wine of
density 0.99 g/ml filling from the base up.
"""
import math, numpy as np
HB, R_BODY, R_NECK = 298.7, 75.9 / 2, 30.0 / 2
Z_BODY, Z_SHOULDER = 200.0, 225.0
GLASS_G, WALL, BASE_T = 511.0, 2.5, 6.0
WINE_ML, RHO = 750.0, 0.99

def r_out(z):
    if z <= Z_BODY: return R_BODY
    if z <= Z_SHOULDER:
        t = (z - Z_BODY) / (Z_SHOULDER - Z_BODY)
        return R_NECK + (R_BODY - R_NECK) * 0.5 * (1 + math.cos(math.pi * t))
    return R_NECK

def bottle_cg():
    z = np.linspace(0, HB, 3000); dz = z[1] - z[0]
    r = np.array([r_out(v) for v in z])
    # glass: surface of revolution + base disc
    dr = np.gradient(r, dz)
    area = 2 * math.pi * r * np.sqrt(1 + dr ** 2) * dz
    base_area = math.pi * R_BODY ** 2
    A = area.sum() + base_area
    g_m = GLASS_G * area / A; g_base = GLASS_G * base_area / A
    glass_cg = (np.sum(g_m * z) + g_base * 0.0) / GLASS_G
    # wine: inner radius r - WALL, from BASE_T up until 750 ml
    ri = np.maximum(r - WALL, 0)
    vol = math.pi * ri ** 2 * dz * (z >= BASE_T)
    cum = np.cumsum(vol); need = WINE_ML * 1000
    k = int(np.searchsorted(cum, need)); fill_z = z[k]
    wm = vol[:k + 1] * RHO / 1000.0
    wine_g = wm.sum(); wine_cg = np.sum(wm * z[:k + 1]) / wine_g
    M = GLASS_G + wine_g
    cg = (GLASS_G * glass_cg + wine_g * wine_cg) / M
    return dict(mass_g=M, cg_from_base_mm=cg, glass_cg=glass_cg, wine_cg=wine_cg, wine_g=wine_g, fill_mm=fill_z)

if __name__ == "__main__":
    print(bottle_cg())
