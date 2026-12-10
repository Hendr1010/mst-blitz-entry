import os
from operator import itemgetter

def main():
    name = os.listdir('/input')[0]
    data = open('/input/' + name, 'rb').read()
    head = data.partition(b'\n')[0]
    n, m = map(int, head.split())
    out = '/output/' + name[:-3] + '.out'
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Fast path: one C-level int conversion pass, triples straight
        # from the shared iterator (no intermediate int list or slices),
        # then sort by weight only -- itemgetter(2) is C, and sorting
        # bare ints beats comparing (w, u, v) tuples. Measured ~20%
        # faster end-to-end on the practice test than slice+zip+sort.
        it = iter(map(int, data.split()))
        next(it)
        next(it)
        edges = list(zip(it, it, it))
        edges.sort(key=itemgetter(2))
        par = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for u, v, w in edges:
            r = u
            while par[r] != r:
                par[r] = par[par[r]]
                r = par[r]
            s = v
            while par[s] != s:
                par[s] = par[par[s]]
                s = par[s]
            if r != s:
                if size[r] < size[s]:
                    r, s = s, r
                par[s] = r
                size[r] += size[s]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open(out, 'w') as f:
        f.write(str(ans) + '\n')

main()
