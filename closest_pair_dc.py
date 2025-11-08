
import random, math, time

def closest_pair(points):
    Px = sorted(points)                # sort by x
    Py = sorted(points, key=lambda p:p[1])
    return _closest_pair(Px, Py)

def _closest_pair(Px, Py):
    n = len(Px)
    if n <= 3:
        d2 = float("inf")
        for i in range(n):
            for j in range(i+1, n):
                d2 = min(d2, (Px[i][0]-Px[j][0])**2 + (Px[i][1]-Px[j][1])**2)
        return d2
    mid = n//2
    Qx, Rx = Px[:mid], Px[mid:]
    midx = Px[mid][0]
    Qy, Ry = [], []
    for p in Py:
        (Qy if p[0] <= midx else Ry).append(p)
    dl = _closest_pair(Qx, Qy)
    dr = _closest_pair(Rx, Ry)
    d2 = min(dl, dr)
    strip = [p for p in Py if (p[0]-midx)**2 < d2]
    # Compare each point with next up to 7 (planar packing)
    m = len(strip)
    for i in range(m):
        k = i+1
        while k < m and (strip[k][1] - strip[i][1])**2 < d2:
            dx = strip[i][0]-strip[k][0]
            dy = strip[i][1]-strip[k][1]
            d2 = min(d2, dx*dx+dy*dy)
            k += 1
    return d2

def _gen_points(n, seed=0):
    random.seed(seed)
    return [(random.random()*10000, random.random()*10000) for _ in range(n)]

def benchmark(ns):
    times = []
    for n in ns:
        pts = _gen_points(n, seed=n)
        t0 = time.perf_counter()
        _ = closest_pair(pts)
        t1 = time.perf_counter()
        times.append(t1-t0)
    return times

if __name__ == "__main__":
    ns = [500, 1_000, 2_000, 5_000, 10_000, 20_000]
    ts = benchmark(ns)
    for n, t in zip(ns, ts):
        print(f"{n},{t:.6f}")
