"""Read the Figure 4 vector error bars from two original arXiv PDFs.

Run with Python 3 and pypdf. The two positional arguments must be the v1
PDFs of 0711.2322 and 0911.3204 respectively. No network or fit libraries.
"""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from math import log
from pathlib import Path
import re
import sys

from pypdf import PdfReader

DIGEST = {
    2007: "c21d65a8897e12ec5f81b32c0dbb83bc91988e41514b8130ec905cfb74f7e03d",
    2009: "a0cbd42e3e6e6def0253025e6c9e0f728de2b5dfb6630d7bb91df0be32dff746",
}
SPACING = {5.85: .123, 6.: .093, 6.2: .068}  # fm in each Table 1
SCALE = {2007: 1030., 2009: 539.8}
# Coordinates below precede the page's transformation matrix.
STROKE = r"(\d+\.?\d*) (\d+\.?\d*) m\s+(\d+\.?\d*) (\d+\.?\d*) l\s+S\s+"
BARS = re.compile(STROKE * 3)
COLOUR = re.compile(r"([.0-9]+ [.0-9]+ [.0-9]+) RG")


def read(path, year):
    if sha256(Path(path).read_bytes()).hexdigest() != DIGEST[year]:
        raise ValueError(f"{year} expected the specified arXiv v1 PDF")
    a = PdfReader(path).pages[6].get_contents().get_data().decode("latin1")
    rows = defaultdict(dict)
    for hit in BARS.finditer(a):
        l,t,r,y,l2,b,r2,y2,x,t2,x2,b2 = map(float, hit.groups())
        # Two equal parallel caps and one shaft centred on both.
        gap = max(map(abs, (l-l2,r-r2,y-t,y2-b,t-t2,b-b2,x-x2)))
        if gap >= .1 or abs(x-(l+r)/2) >= 1 or not 44 <= r-l <= 54:
            continue
        right, low = x > 3000, t < 5500
        colour = COLOUR.findall(a[:hit.start()])[-1]
        if year == 2007:
            x0, y0 = (1126.5,3138.5)[right], (6333.5,4855.5)[low]
            beta = {"0 0 0":6., "0 0 1":5.85}[colour]
            distance = (x-x0)/1546.  # fm
            panel = "bdce"
        else:
            x0, y0 = (1108.57,3312.97)[right], (6453.18,4817.58)[low]
            beta = {"0 0 1":6., "1 0 0":5.85, "0.00001526 0.399902 0":6.2}[colour]
            distance = (x-x0)/(2879.33-1108.57)  # axis spans two r0
            panel = "bcde"
        n = round(distance/SPACING[beta])
        key = panel[2*low+right]
        row = rows[beta,n]
        if key in row:
            raise ValueError((year,beta,n,key))
        row[key] = (distance, ((t+b)/2-y0)/SCALE[year], (abs(t-b)/2+1)/SCALE[year])
    return rows


def projections(rows, year, beta):
    obs = {}
    for (coupling,n),row in sorted(rows.items()):
        if coupling != beta or sorted(row) != list("bcde"):
            continue
        b,c,d,e = (row[k][1] for k in "bcde")
        db,dc,dd,de = (row[k][2] for k in "bcde")
        w, dw = -b-c/3, db+dc/3
        h, dh = -2*(d+e/3), 2*(dd+de/3)
        # Exact separation index and rounded scale from Table 1.
        length = n*SPACING[beta]/(.19732698 if year == 2007 else .5)
        obs[n] = (w, dw, h, dh, length*(2*w-h)/3, length*(2*dw+dh)/3)
    return obs


def ratio(obs, i, j):
    a,b = obs[i],obs[j]
    w,h = b[0]-a[0], b[2]-a[2]
    dw,dh = a[1]+b[1], a[3]+b[3]
    if min(w-dw,h-dh) <= 0:
        raise ValueError("Both differences must stay positive")
    return w/(w+h), (w-dw)/(w-dw+h+dh), (w+dw)/(w+dw+h-dh)


def range_for_log(obs, start):
    """Intersection over triples. A reversed range means no joint fit."""
    lo, hi = [], []
    for i,j,k in combinations([n for n in obs if n >= start],3):
        t = (k-j)/(k-i)
        gap = log(j)-t*log(i)-(1-t)*log(k)
        a,b,c = obs[i],obs[j],obs[k]
        center = (b[4]-t*a[4]-(1-t)*c[4])/gap
        radius = (b[5]+t*a[5]+(1-t)*c[5])/gap
        lo.append((center-radius,(i,j,k)))
        hi.append((center+radius,(i,j,k)))
    return max(lo),min(hi)


def main(files):
    for year,path in zip((2007,2009),files):
        rows = read(path,year)
        for beta in sorted({k[0] for k in rows}):
            obs = projections(rows,year,beta)
            i,j = (5,9) if beta == 6 else (4,7)
            print(f"{year} beta={beta:.2f}  complete n={list(obs)}")
            print("  n      W       dW       B       dB       Y       dY")
            for n,row in obs.items():
                print("%3d" % n, *(f"{v:8.5f}" for v in row))
            print(f"  ratio [{i},{j}] center, lower, upper",
                  *("%.5f" % x for x in ratio(obs,i,j)))
            for first in (min(obs),i):
                (a,left),(b,right) = range_for_log(obs,first)
                print(f"  n>={first}  log coefficient  {a:.5f} {left}  {b:.5f} {right}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
