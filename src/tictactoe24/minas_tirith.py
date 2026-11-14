# ============================================================================
#  MINAS TIRITH - citta' voxel per Blender 4.2 LTS (bpy + numpy incluso)
#  Eseguire dal Text Editor di Blender (Alt+P) oppure:
#      blender --background --python minas_tirith.py
#  Tutta la citta' e' UNA sola mesh: vengono generate solo le facce esposte
#  dei voxel (nessun cubo nascosto, nessun oggetto per singolo voxel).
# ============================================================================
import bpy
import math
import time
import numpy as np
from mathutils import Vector

# ------------------------------- CONFIGURAZIONE ------------------------------
VOX = 0.1                 # lato di un voxel in unita' Blender
SEED = 3019               # cambia il seme per una citta' diversa
USE_CYCLES = False        # False = EEVEE (veloce), True = Cycles su CPU
RENDER_SAMPLES = 64
RES_X, RES_Y = 1920, 1080

NX, NY, NZ = 350, 320, 200          # dimensioni della griglia voxel
CX, CY = 200, 160                   # centro della citta' (est = +X, monte = -X)
G = 4                               # spessore del terreno (quota della piana)
RADII = [116, 100, 85, 71, 58, 46, 35]      # raggi delle 7 cerchie di mura
STEP = 13                                   # dislivello fra un livello e l'altro
FLOOR = [G + i * STEP for i in range(7)]    # quota del pavimento di ogni livello
GATE_DEG = [0, 42, -42, 42, -42, 42]        # angolo delle porte (alternate SE / NE)
TOWERS_PER_WALL = [20, 16, 14, 12, 10, 8, 8]

# nome, colore RGB, emissione, metallico
MATERIALS = [
    ("Grass",      (0.30, 0.52, 0.20), 0.0, 0.0),
    ("GrassDark",  (0.22, 0.42, 0.16), 0.0, 0.0),
    ("Field",      (0.72, 0.63, 0.28), 0.0, 0.0),
    ("Road",       (0.55, 0.45, 0.32), 0.0, 0.0),
    ("Rock",       (0.29, 0.28, 0.29), 0.0, 0.0),
    ("RockDark",   (0.20, 0.20, 0.22), 0.0, 0.0),
    ("RockLight",  (0.38, 0.37, 0.37), 0.0, 0.0),
    ("Snow",       (0.95, 0.96, 0.98), 0.0, 0.0),
    ("Wall",       (0.88, 0.87, 0.83), 0.0, 0.0),
    ("WallShade",  (0.76, 0.75, 0.72), 0.0, 0.0),
    ("WallDark",   (0.60, 0.60, 0.59), 0.0, 0.0),
    ("Pave",       (0.66, 0.65, 0.62), 0.0, 0.0),
    ("House",      (0.85, 0.82, 0.74), 0.0, 0.0),
    ("HouseGrey",  (0.72, 0.72, 0.70), 0.0, 0.0),
    ("RoofSlate",  (0.33, 0.38, 0.46), 0.0, 0.0),
    ("RoofDark",   (0.24, 0.26, 0.32), 0.0, 0.0),
    ("Window",     (0.06, 0.06, 0.09), 0.0, 0.0),
    ("WindowLit",  (1.00, 0.78, 0.35), 4.0, 0.0),
    ("Wood",       (0.33, 0.21, 0.11), 0.0, 0.0),
    ("Water",      (0.20, 0.45, 0.80), 0.0, 0.0),
    ("WhiteTree",  (0.97, 0.97, 0.95), 0.0, 0.0),
    ("Leaf",       (0.16, 0.40, 0.14), 0.0, 0.0),
    ("Trunk",      (0.30, 0.20, 0.10), 0.0, 0.0),
    ("Skin",       (0.85, 0.65, 0.50), 0.0, 0.0),
    ("ClothBlue",  (0.15, 0.25, 0.55), 0.0, 0.0),
    ("ClothRed",   (0.60, 0.12, 0.10), 0.0, 0.0),
    ("ClothBrown", (0.45, 0.33, 0.20), 0.0, 0.0),
    ("Armor",      (0.08, 0.08, 0.10), 0.0, 0.6),
    ("Silver",     (0.80, 0.82, 0.86), 0.0, 1.0),
]
ID = {m[0]: i + 1 for i, m in enumerate(MATERIALS)}     # 0 = aria


# =============================================================================
#  1) COSTRUZIONE DELLA GRIGLIA VOXEL
# =============================================================================
def build_voxels():
    rng = np.random.default_rng(SEED)
    vox = np.zeros((NX, NY, NZ), dtype=np.uint8)

    GRASS, GRASSD, FIELD, ROAD = ID["Grass"], ID["GrassDark"], ID["Field"], ID["Road"]
    ROCK, ROCKD, ROCKL, SNOW = ID["Rock"], ID["RockDark"], ID["RockLight"], ID["Snow"]
    WALL, WALLSH, WALLDK, PAVE = ID["Wall"], ID["WallShade"], ID["WallDark"], ID["Pave"]
    HOUSE, HOUSEG, SLATE, ROOFD = ID["House"], ID["HouseGrey"], ID["RoofSlate"], ID["RoofDark"]
    WINDOW, WINLIT, WOOD, WATER = ID["Window"], ID["WindowLit"], ID["Wood"], ID["Water"]
    WTREE, LEAF, TRUNK, SKIN = ID["WhiteTree"], ID["Leaf"], ID["Trunk"], ID["Skin"]
    BLUE, RED, BROWN, ARMOR, SILVER = ID["ClothBlue"], ID["ClothRed"], ID["ClothBrown"], ID["Armor"], ID["Silver"]

    X2, Y2 = np.meshgrid(np.arange(NX), np.arange(NY), indexing="ij")
    DX = X2 - CX
    DY = Y2 - CY
    RR = np.hypot(DX, DY)
    TH = np.arctan2(DY, DX)
    ZZ = np.arange(NZ)

    def angd(a):
        return (a + np.pi) % (2 * np.pi) - np.pi

    def cols(mask, z0, z1, mat):
        """Riempie le colonne della maschera 2D per z in [z0, z1). z0/z1/mat: scalari o mappe 2D."""
        if not mask.any():
            return
        xs = np.flatnonzero(mask.any(axis=1))
        ys = np.flatnonzero(mask.any(axis=0))
        xa, xb, ya, yb = xs[0], xs[-1] + 1, ys[0], ys[-1] + 1
        m = mask[xa:xb, ya:yb]
        a = z0[xa:xb, ya:yb] if isinstance(z0, np.ndarray) else np.full(m.shape, z0)
        b = z1[xa:xb, ya:yb] if isinstance(z1, np.ndarray) else np.full(m.shape, z1)
        za = int(max(0, a[m].min()))
        zb = int(min(NZ, b[m].max()))
        if zb <= za:
            return
        z = ZZ[za:zb][None, None, :]
        m3 = m[:, :, None] & (z >= a[:, :, None]) & (z < b[:, :, None])
        sub = vox[xa:xb, ya:yb, za:zb]
        if isinstance(mat, np.ndarray):
            sub[m3] = np.broadcast_to(mat[xa:xb, ya:yb, None], m3.shape)[m3]
        else:
            sub[m3] = mat

    def box(x0, x1, y0, y1, z0, z1, mat):
        x0, y0, z0 = max(0, int(x0)), max(0, int(y0)), max(0, int(z0))
        x1, y1, z1 = min(NX, int(x1)), min(NY, int(y1)), min(NZ, int(z1))
        if x1 > x0 and y1 > y0 and z1 > z0:
            vox[x0:x1, y0:y1, z0:z1] = mat

    def setv(x, y, z, mat):
        if 0 <= x < NX and 0 <= y < NY and 0 <= z < NZ:
            vox[x, y, z] = mat

    def tower(xc, yc, half, z0, z1, mat=WALL):
        """Torre quadrata merlata con feritoie."""
        box(xc - half, xc + half + 1, yc - half, yc + half + 1, z0, z1, mat)
        for dx in range(-half, half + 1):
            for dy in range(-half, half + 1):
                if max(abs(dx), abs(dy)) == half:
                    setv(xc + dx, yc + dy, z1, mat)
                    if (dx + dy) % 2 == 0:
                        setv(xc + dx, yc + dy, z1 + 1, mat)
        for dx, dy in ((half, 0), (-half, 0), (0, half), (0, -half)):
            setv(xc + dx, yc + dy, z1 - 3, WINDOW)
            setv(xc + dx, yc + dy, z1 - 4, WINDOW)

    def person(x, y, z, body, tall=2, head=SKIN):
        if not (0 <= x < NX and 0 <= y < NY):
            return False
        if vox[x, y, z - 1] == 0 or vox[x, y, z:z + tall + 1].any():
            return False
        vox[x, y, z:z + tall - 1] = body
        vox[x, y, z + tall - 1] = head
        return True

    # ---------------------------------------------------------- piana del Pelennor
    vox[:, :, :G] = GRASS
    top = vox[:, :, G - 1]
    patch = np.sin(X2 * 0.09 + 1.0) * np.cos(Y2 * 0.11) + np.sin((X2 + Y2) * 0.05)
    top[patch > 0.5] = GRASSD
    for _ in range(26):                                   # campi coltivati
        fx, fy = int(rng.integers(CX - 40, NX - 22)), int(rng.integers(6, NY - 26))
        fw, fh = int(rng.integers(12, 26)), int(rng.integers(10, 22))
        sel = np.zeros((NX, NY), dtype=bool)
        sel[fx:fx + fw, fy:fy + fh] = True
        sel &= (RR > RADII[0] + 7) & (np.abs(DY) > 6)
        top[sel] = FIELD if rng.random() < 0.6 else GRASSD
    top[(np.abs(DY) <= 2) & (DX > RADII[0] - 6)] = ROAD   # strada verso il Grande Cancello
    top[RR <= RADII[0] - 4] = PAVE                        # selciato del primo livello

    # ---------------------------------------------------------- prima cerchia (muro libero)
    R0 = RADII[0]
    cols((RR <= R0) & (RR > R0 - 4), G, G + 13, WALL)
    par = (RR <= R0) & (RR > R0 - 1.5)
    cols(par, G + 13, G + 15, WALL)
    cols(par & (np.floor(TH * R0 / 2).astype(int) % 2 == 0), G + 15, G + 16, WALL)

    # ---------------------------------------------------------- terrazze dei livelli 2..7
    for i in range(1, 7):
        R, F = RADII[i], FLOOR[i]
        cols(RR <= R, G, F, WALL)
        shell = (RR <= R) & (RR > R - 1.5)
        vox[:, :, F - 1][RR <= R - 1.5] = PAVE
        vox[:, :, F - 1][shell] = WALLDK                  # marcapiano
        cols(shell, F, F + 2, WALL)                       # parapetto
        cols(shell & (np.floor(TH * R / 2).astype(int) % 2 == 0), F + 2, F + 3, WALL)   # merli

    # ---------------------------------------------------------- case sui livelli 1..6
    for i in range(6):
        F = FLOOR[i]
        r_in = RADII[i + 1] + 0.5
        r_lim = RADII[i] - (4.0 if i == 0 else 1.5) - 3.5      # lascia libera la strada
        avail = r_lim - r_in
        nsect = int(2 * math.pi * (r_in + 3) / 8)
        u = (TH + math.pi) / (2 * math.pi) * nsect
        k = np.clip(np.floor(u).astype(int), 0, nsect - 1)
        frac = u - np.floor(u)
        depth = np.minimum(rng.integers(4, 8, nsect), int(avail)).astype(float)
        height = rng.integers(5, 11, nsect)
        height[rng.random(nsect) < 0.12] += 3
        height = np.minimum(height, 12)
        wallm = rng.choice(np.array([HOUSE, HOUSE, HOUSEG, WALL], dtype=np.uint8), nsect)
        roofm = rng.choice(np.array([SLATE, SLATE, ROOFD, WALLSH], dtype=np.uint8), nsect)
        winm = np.where(rng.random(nsect) < 0.3, WINLIT, WINDOW).astype(np.uint8)
        dm, hm = depth[k], height[k]

        excl = (DX > 0) & (np.abs(DY) <= 11)                   # sperone di roccia e piazza del cancello
        for gi, arcw in ((i + 1, 9.0), (i, 6.0)):              # piazzette davanti alle porte
            if 1 <= gi <= 5:
                excl |= np.abs(angd(TH - math.radians(GATE_DEG[gi]))) * r_in < arcw
        bm = (RR > r_in) & (RR <= r_in + dm) & ~excl & (frac >= 0.14)
        cols(bm, F, F + hm, wallm[k])
        cols(bm, F + hm, F + hm + 1, roofm[k])
        pitched = roofm[k] != WALLSH                           # tetto a due falde (a gradini)
        cols(bm & pitched & (RR > r_in + 1.2) & (RR <= r_in + dm - 1.2) & (frac > 0.27) & (frac < 0.87),
             F + hm + 1, F + hm + 2, roofm[k])
        face = bm & (RR > r_in + dm - 1.0)                     # facciata sulla strada
        fc = np.floor(frac * 7).astype(int)
        for row in (2, 5, 8):
            cols(face & (fc % 2 == 1) & (hm >= row + 2), F + row, F + row + 1, winm[k])
        cols(face & (fc == 3), F, F + 2, WOOD)                 # porta

    # ---------------------------------------------------------- sperone di roccia ("la prua")
    F6 = FLOOR[6]
    L = RADII[1] + 8
    w = 1.5 + 6.5 * (1 - DX / L)
    pm = (DX >= 0) & (DX <= L) & (np.abs(DY) <= w)
    cols(pm, G, F6 - 7, ROCK)
    cols(pm, F6 - 7, F6, WALL)
    vox[:, :, F6 - 1][pm] = PAVE
    cols(pm & (RR > RADII[6]) & ((np.abs(DY) > w - 1.2) | (DX > L - 1.5)), F6 - 1, F6 + 1, WALL)
    for i in range(1, 6):                                      # gallerie che attraversano lo sperone
        xt = CX + RADII[i] - 4
        box(xt - 1, xt + 2, CY - 12, CY + 13, FLOOR[i], FLOOR[i] + 5, 0)
        box(xt, xt + 1, CY - 12, CY + 13, FLOOR[i] + 5, FLOOR[i] + 6, 0)

    # ---------------------------------------------------------- torri lungo le mura
    for i in range(7):
        R = RADII[i]
        zb = G if i == 0 else FLOOR[i - 1]
        wt = G + 15 if i == 0 else FLOOR[i] + 2
        for ang in np.linspace(-150, 150, TOWERS_PER_WALL[i]):
            if abs(ang) < 9:
                continue
            if i < 6 and abs(ang - GATE_DEG[i]) < 11:
                continue
            a = math.radians(ang)
            rr = R - (2.0 if i == 0 else 1.5)
            tower(int(round(CX + rr * math.cos(a))), int(round(CY + rr * math.sin(a))), 2, zb, wt + 3)

    # ---------------------------------------------------------- Grande Cancello
    gx = CX + R0
    box(gx - 5, gx + 1, CY - 4, CY + 5, G + 13, G + 18, WALL)      # corpo di guardia sopra la porta
    for dy in range(-4, 5, 2):
        box(gx - 5, gx + 1, CY + dy, CY + dy + 1, G + 18, G + 19, WALL)
    box(gx - 5, gx + 2, CY - 2, CY + 3, G, G + 8, 0)               # varco
    box(gx - 5, gx + 2, CY - 1, CY + 2, G + 8, G + 9, 0)           # arco
    box(gx - 3, gx - 2, CY - 2, CY + 3, G, G + 8, WOOD)            # battenti
    box(gx - 3, gx - 2, CY - 1, CY + 2, G + 8, G + 9, WOOD)
    box(gx - 3, gx - 2, CY - 2, CY + 3, G + 2, G + 3, ARMOR)       # fasce di ferro
    box(gx - 3, gx - 2, CY - 2, CY + 3, G + 5, G + 6, ARMOR)
    tower(gx - 1, CY - 7, 3, G, G + 21)
    tower(gx - 1, CY + 7, 3, G, G + 21)

    # ---------------------------------------------------------- porte delle cerchie interne
    for i in range(1, 6):
        R, zb = RADII[i], FLOOR[i - 1]
        a = math.radians(GATE_DEG[i])
        arc = np.abs(angd(TH - a)) * R
        shell = (RR <= R) & (RR > R - 1.5)
        cols(shell & (arc <= 2.5), zb, zb + 6, WOOD)
        cols(shell & (arc <= 1.5), zb + 6, zb + 7, WOOD)
        cols(shell & (arc <= 2.5), zb + 3, zb + 4, ARMOR)
        for s in (-1, 1):
            at = a + s * 6.5 / R
            tower(int(round(CX + (R - 1.0) * math.cos(at))), int(round(CY + (R - 1.0) * math.sin(at))),
                  2, zb, FLOOR[i] + 6)

    # ---------------------------------------------------------- Cittadella (settimo livello)
    box(CX + RADII[6] - 3, CX + RADII[6] + 2, CY - 2, CY + 3, F6, F6 + 4, 0)   # passaggio verso lo sperone

    # Torre Bianca di Ecthelion
    tx, ty = CX + 2, CY
    tiers = [(5, 26), (4, 46), (3, 60), (2, 68), (1, 74)]
    prev = 0
    for half, topz in tiers:
        box(tx - half, tx + half + 1, ty - half, ty + half + 1, F6 + prev, F6 + topz, WALL)
        for dx in range(-half, half + 1):
            for dy in range(-half, half + 1):
                if max(abs(dx), abs(dy)) == half and (dx + dy) % 2 == 0:
                    setv(tx + dx, ty + dy, F6 + topz, WALL)
        for z in range(F6 + prev + 4, F6 + topz - 2, 6):            # finestre a feritoia
            for dx, dy in ((half, 0), (-half, 0), (0, half), (0, -half)):
                setv(tx + dx, ty + dy, z, WINDOW)
                setv(tx + dx, ty + dy, z + 1, WINDOW)
        prev = topz
    box(tx, tx + 1, ty, ty + 1, F6 + 74, F6 + 84, SILVER)           # guglia e asta
    box(tx + 1, tx + 6, ty, ty + 1, F6 + 80, F6 + 84, ARMOR)        # stendardo nero di Gondor
    setv(tx + 3, ty, F6 + 81, WTREE)
    setv(tx + 3, ty, F6 + 82, WTREE)
    box(tx + 5, tx + 6, ty - 1, ty + 2, F6, F6 + 4, WOOD)           # portone della torre

    # Sala dei Re dietro la torre
    hx0, hx1 = CX - 24, CX - 3
    box(hx0, hx1, CY - 8, CY + 9, F6, F6 + 12, WALL)
    for kk in range(9):
        box(hx0 - 1, hx1, CY - 8 + kk, CY + 9 - kk, F6 + 12 + kk, F6 + 13 + kk, SLATE)
    for x in range(hx0 + 2, hx1 - 1, 3):
        for yy in (CY - 8, CY + 8):
            vox[x, yy, F6 + 3:F6 + 9] = WINLIT if (x // 3) % 2 else WINDOW

    # Caserme della Guardia ai lati
    for s in (-1, 1):
        y0, y1 = (CY + 16, CY + 26) if s > 0 else (CY - 25, CY - 15)
        box(CX - 10, CX + 8, y0, y1, F6, F6 + 7, HOUSE)
        box(CX - 10, CX + 8, y0, y1, F6 + 7, F6 + 8, SLATE)
        box(CX - 9, CX + 7, y0 + 2, y1 - 2, F6 + 8, F6 + 9, SLATE)
        yf = y0 if s > 0 else y1 - 1
        for x in range(CX - 8, CX + 7, 3):
            vox[x, yf, F6 + 3:F6 + 5] = WINDOW
        vox[CX - 1:CX + 1, yf, F6:F6 + 3] = WOOD

    # Cortile della Fontana e Albero Bianco
    fx, fy = CX + 15, CY
    box(fx - 2, fx + 3, fy - 2, fy + 3, F6, F6 + 1, WALLSH)
    box(fx - 1, fx + 2, fy - 1, fy + 2, F6, F6 + 1, WATER)
    vox[fx, fy, F6:F6 + 3] = WALL
    vox[fx, fy, F6 + 3] = WATER
    wx, wy = CX + 23, CY
    vox[wx, wy, F6:F6 + 5] = WTREE
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            for dz in range(-2, 4):
                if dx * dx + dy * dy + dz * dz <= 10 and rng.random() < 0.42:
                    setv(wx + dx, wy + dy, F6 + 6 + dz, WTREE)
    for gx_, gy_ in ((wx - 2, wy - 3), (wx - 2, wy + 3), (wx + 3, wy - 3), (wx + 3, wy + 3),
                     (tx + 7, ty - 3), (tx + 7, ty + 3), (fx, fy - 5), (fx, fy + 5)):
        person(gx_, gy_, F6, ARMOR, tall=3, head=SILVER)           # Guardie della Cittadella

    # ---------------------------------------------------------- Monte Mindolluin
    def gauss(px, py, sx, sy, amp):
        return amp * np.exp(-(((X2 - px) / sx) ** 2 + ((Y2 - py) / sy) ** 2))

    m = gauss(CX - 110, CY, 70, 95, 150) + gauss(CX - 95, CY - 105, 50, 45, 120) + gauss(CX - 100, CY + 110, 50, 50, 130)
    base = np.maximum(0.0, m - 14.0) * 1.1
    base *= np.clip(np.minimum(np.minimum(X2, Y2), NY - 1 - Y2) / 30.0, 0, 1)   # sfuma ai bordi
    base += 14 * np.abs(np.sin(X2 * 0.045 + Y2 * 0.03)) * np.clip(base / 40.0, 0, 1)   # creste
    rough = (5 * np.sin(X2 * 0.21 + Y2 * 0.13) * np.sin(Y2 * 0.17 - X2 * 0.07)
             + 3 * np.sin(X2 * 0.53 + 1.7) * np.sin(Y2 * 0.47) + rng.random((NX, NY)) * 2.5)
    mh = base + rough * np.clip(base / 12.0, 0, 1)
    mtop = G + np.floor(mh).astype(int)
    mmask = mh >= 1.0
    cols(mmask, G, mtop, ROCK)
    cols(mmask & (mh < 6), mtop - 1, mtop, GRASSD)                              # pendici erbose
    snowline = (128 + 8 * np.sin(X2 * 0.11) * np.cos(Y2 * 0.09) + rng.random((NX, NY)) * 4).astype(int)
    cols(mmask & (mtop > snowline), np.maximum(snowline, mtop - 3), mtop, SNOW)

    # ---------------------------------------------------------- variazioni di colore "a blocchi"
    r8 = rng.integers(0, 256, vox.shape, dtype=np.uint8)
    vox[(vox == WALL) & (r8 < 45)] = WALLSH
    vox[(vox == ROCK) & (r8 < 70)] = ROCKD
    vox[(vox == ROCK) & (r8 > 205)] = ROCKL
    vox[(vox == HOUSE) & (r8 < 28)] = HOUSEG
    vox[(vox == PAVE) & (r8 < 30)] = WALLSH
    del r8

    # ---------------------------------------------------------- alberi nella piana
    planted = 0
    for _ in range(900):
        if planted >= 110:
            break
        x, y = int(rng.integers(3, NX - 3)), int(rng.integers(3, NY - 3))
        if RR[x, y] < R0 + 8 or abs(y - CY) < 6 or vox[x, y, G] != 0 or vox[x, y, G - 1] == FIELD:
            continue
        if vox[x - 2:x + 3, y - 2:y + 3, G:G + 6].any():
            continue
        vox[x, y, G:G + 3] = TRUNK
        box(x - 1, x + 2, y - 1, y + 2, G + 2, G + 4, LEAF)
        vox[x, y, G + 2] = TRUNK
        vox[x, y, G + 4] = LEAF
        planted += 1

    # ---------------------------------------------------------- abitanti e soldati
    cloth = [BLUE, RED, BROWN, HOUSEG, BROWN]
    for i in range(6):
        placed = 0
        for _ in range(400):
            if placed >= 30 - 3 * i:
                break
            a = rng.uniform(-2.4, 2.4)
            rr = RADII[i] - (6.5 if i == 0 else 3.5) + rng.uniform(-1.2, 1.2)
            x, y = int(round(CX + rr * math.cos(a))), int(round(CY + rr * math.sin(a)))
            if person(x, y, FLOOR[i], cloth[int(rng.integers(len(cloth)))]):
                placed += 1
    for j in range(7):                                       # picchetto davanti al Grande Cancello
        for s in (-4, 4):
            person(gx + 5 + j * 3, CY + s, G, ARMOR, tall=3, head=SILVER)
    hx = gx + 30                                             # un cavaliere bianco in arrivo
    box(hx, hx + 3, CY, CY + 1, G + 1, G + 2, WTREE)
    setv(hx, CY, G, WTREE)
    setv(hx + 2, CY, G, WTREE)
    setv(hx, CY, G + 2, WTREE)
    setv(hx - 1, CY, G + 2, WTREE)
    setv(hx + 1, CY, G + 2, HOUSEG)
    setv(hx + 1, CY, G + 3, SKIN)

    return vox


# =============================================================================
#  2) DA VOXEL A MESH: solo le facce esposte, una mesh, un materiale per colore
# =============================================================================
FACE_DIRS = [
    (0, +1, ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))),
    (0, -1, ((0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0))),
    (1, +1, ((0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0))),
    (1, -1, ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1))),
    (2, +1, ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))),
    (2, -1, ((0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0))),
]


def voxels_to_object(vox, materials):
    solid = vox > 0
    vert_chunks, mat_chunks = [], []
    for axis, sign, corners in FACE_DIRS:
        exposed = solid.copy()
        a = [slice(None)] * 3
        b = [slice(None)] * 3
        if sign > 0:
            a[axis], b[axis] = slice(0, -1), slice(1, None)
        else:
            a[axis], b[axis] = slice(1, None), slice(0, -1)
        exposed[tuple(a)] &= ~solid[tuple(b)]          # faccia visibile solo se il vicino e' aria
        if axis == 2 and sign < 0:
            exposed[:, :, 0] = False                   # il fondo del terreno non si vede mai
        idx = np.argwhere(exposed)
        if len(idx) == 0:
            continue
        mat_chunks.append(vox[exposed])
        quads = idx[:, None, :].astype(np.float32) + np.array(corners, dtype=np.float32)[None, :, :]
        vert_chunks.append(quads.reshape(-1, 3))

    verts = np.concatenate(vert_chunks)
    verts -= np.array((CX, CY, 0), dtype=np.float32)
    verts *= VOX
    mat_index = np.concatenate(mat_chunks).astype(np.int32) - 1
    nf = len(mat_index)

    mesh = bpy.data.meshes.new("MinasTirithMesh")
    mesh.vertices.add(nf * 4)
    mesh.loops.add(nf * 4)
    mesh.polygons.add(nf)
    mesh.vertices.foreach_set("co", verts.ravel())
    mesh.loops.foreach_set("vertex_index", np.arange(nf * 4, dtype=np.int32))
    mesh.polygons.foreach_set("loop_start", np.arange(0, nf * 4, 4, dtype=np.int32))
    if bpy.app.version < (4, 0, 0):
        mesh.polygons.foreach_set("loop_total", np.full(nf, 4, dtype=np.int32))
    mesh.polygons.foreach_set("material_index", mat_index)
    for mat in materials:
        mesh.materials.append(mat)
    mesh.update(calc_edges=True)

    obj = bpy.data.objects.new("MinasTirith", mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj, nf


# =============================================================================
#  3) SCENA: pulizia, materiali, camera, luci, render
# =============================================================================
def clear_scene():
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
        for block in list(coll):
            if block.users == 0:
                coll.remove(block)


def make_materials():
    mats = []
    for name, rgb, emission, metallic in MATERIALS:
        mat = bpy.data.materials.new("MT_" + name)
        mat.diffuse_color = (rgb[0], rgb[1], rgb[2], 1.0)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf is not None:
            bsdf.inputs["Base Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
            bsdf.inputs["Roughness"].default_value = 0.35 if metallic > 0 else 0.9
            bsdf.inputs["Metallic"].default_value = metallic
            if emission > 0:
                for key in ("Emission Color", "Emission"):
                    if key in bsdf.inputs:
                        bsdf.inputs[key].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
                        break
                if "Emission Strength" in bsdf.inputs:
                    bsdf.inputs["Emission Strength"].default_value = emission
        mats.append(mat)
    return mats


def set_if(obj, name, value):
    if hasattr(obj, name):
        try:
            setattr(obj, name, value)
        except Exception:
            pass


def look_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def setup_scene():
    scene = bpy.context.scene

    # --- camera: da est-sud-est, rialzata, con tutta la citta' (e il monte) in campo
    cam_data = bpy.data.cameras.new("Camera")
    cam_data.lens = 35
    cam_data.clip_start = 0.1
    cam_data.clip_end = 1000
    cam = bpy.data.objects.new("Camera", cam_data)
    scene.collection.objects.link(cam)
    target = Vector((-1.0, 0.0, 7.5))
    cam.location = target + Vector((0.82, -0.47, 0.36)).normalized() * 58.0
    look_at(cam, target)
    scene.camera = cam

    # --- sole del mattino da est + luce di riempimento fredda
    sun_data = bpy.data.lights.new("Sun", type="SUN")
    sun_data.energy = 4.0
    sun_data.color = (1.0, 0.95, 0.86)
    sun_data.angle = math.radians(2.5)
    sun = bpy.data.objects.new("Sun", sun_data)
    scene.collection.objects.link(sun)
    sun.location = (30, 26, 34)
    look_at(sun, (0, 0, 0))

    fill_data = bpy.data.lights.new("Fill", type="SUN")
    fill_data.energy = 0.35
    fill_data.color = (0.75, 0.85, 1.0)
    set_if(fill_data, "use_shadow", False)
    fill = bpy.data.objects.new("Fill", fill_data)
    scene.collection.objects.link(fill)
    fill.location = (20, -40, 25)
    look_at(fill, (0, 0, 5))

    # --- cielo
    world = bpy.data.worlds.new("Sky")
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg is not None:
        bg.inputs[0].default_value = (0.50, 0.70, 0.95, 1.0)
        bg.inputs[1].default_value = 0.6
    scene.world = world

    # --- motore di render (nessuna GPU specifica richiesta)
    if USE_CYCLES:
        scene.render.engine = "CYCLES"
        scene.cycles.device = "CPU"
        scene.cycles.samples = RENDER_SAMPLES
        set_if(scene.cycles, "use_denoising", True)
    else:
        for engine in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):      # 4.2 LTS / altre versioni
            try:
                scene.render.engine = engine
                break
            except TypeError:
                continue
        set_if(scene.eevee, "taa_render_samples", RENDER_SAMPLES)
        set_if(scene.eevee, "use_shadows", True)
        set_if(scene.eevee, "use_gtao", True)
        set_if(scene.eevee, "use_soft_shadows", True)
    scene.render.resolution_x = RES_X
    scene.render.resolution_y = RES_Y
    scene.render.resolution_percentage = 100
    set_if(scene.view_settings, "look", "AgX - Medium High Contrast")

    # --- nel viewport: vista camera con i materiali
    screen = getattr(bpy.context, "screen", None)
    if screen is not None:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                for space in area.spaces:
                    if space.type == "VIEW_3D":
                        space.shading.type = "MATERIAL"
                        space.region_3d.view_perspective = "CAMERA"


def main():
    t0 = time.time()
    clear_scene()
    materials = make_materials()
    vox = build_voxels()
    obj, faces = voxels_to_object(vox, materials)
    setup_scene()
    print("Minas Tirith: %d voxel pieni, %d facce, 1 oggetto, %d materiali, %.1f s"
          % (int(np.count_nonzero(vox)), faces, len(materials), time.time() - t0))


main()
