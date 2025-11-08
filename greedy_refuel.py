
import heapq, random, time, math

def min_refuel_stops(target, start_fuel, stations):
    """
    stations: list of (position, fuel) sorted by position
    Greedy strategy: advance as far as possible; when stuck, refuel from the largest fuel among all passed stations (max-heap).
    Returns minimal number of refuels or -1 if unreachable.
    """
    maxheap = []
    fuel = start_fuel
    prev = 0
    stops = 0
    i = 0
    n = len(stations)
    while fuel < target:
        # push all reachable stations' fuel into heap
        while i < n and stations[i][0] <= fuel:
            heapq.heappush(maxheap, -stations[i][1])
            i += 1
        if not maxheap:
            return -1
        fuel += -heapq.heappop(maxheap)
        stops += 1
    return stops

def _gen_instance(n, seed=0):
    random.seed(seed)
    # positions increasing up to target-1
    target = 10_000 + 50 * n
    # station positions not too dense; ensure reachability with enough fuel
    positions = sorted(random.sample(range(1, target-1), n))
    fuels = [random.randint(100, 600) for _ in range(n)]
    stations = list(zip(positions, fuels))
    start_fuel = random.randint(200, 1000)
    # Boost some later stations to keep reachable
    for k in range(n//20+1):
        idx = random.randrange(n)
        stations[idx] = (stations[idx][0], stations[idx][1] + 800)
    stations.sort()
    return target, start_fuel, stations

def benchmark(ns):
    times = []
    for n in ns:
        target, start_fuel, stations = _gen_instance(n, seed=n)
        t0 = time.perf_counter()
        _ = min_refuel_stops(target, start_fuel, stations)
        t1 = time.perf_counter()
        times.append(t1-t0)
    return times

if __name__ == "__main__":
    ns = [500, 1_000, 2_000, 5_000, 10_000, 20_000]
    ts = benchmark(ns)
    for n, t in zip(ns, ts):
        print(f"{n},{t:.6f}")
