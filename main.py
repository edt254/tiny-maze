import glob
d, = glob.glob('/input/*')
s = open(d.replace('in', 'out'), 'w')
n = open(d).read().split()
for row in range(int(n.pop(0))):
    line = int(n.pop(0))
    file = int(n.pop(0))
    argv = '#' * (file + 1) + '#'.join(n.pop(0) for row in range(line)) + '#' * (file + 1)
    dist = {argv.find('S'): 0}
    rows = list(dist)
    for node in rows:
        for nxt in (node + 1, node + file + 1, node - 1, node - file - 1):
            if argv[nxt] > '#' and nxt not in dist:
                dist[nxt] = dist[node] + 1; rows.append(nxt)
    print(dist.get(argv.find('E'), -1), file=s)