import os
import sys

WALL = 35  # ord('#')


def solve_batch(data):
    toks = data.split()
    if not toks:
        return []
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        w = c + 2
        # flat grid padded with walls; walls are '#', everything else open
        g = bytearray(b'#' * (w * (r + 2)))
        start = -1
        target = -1
        for row in range(r):
            line = toks[idx]
            idx += 1
            base = (row + 1) * w + 1
            g[base:base + c] = line
            s = line.find(b'S')
            if s >= 0:
                start = base + s
            e = line.find(b'E')
            if e >= 0:
                target = base + e
        out.append(bfs(g, w, start, target))
    return out


def bfs(g, w, start, target):
    # BFS layer by layer; visited cells are overwritten with '#' in the
    # mutable padded grid, so no separate visited/dist arrays are needed.
    # Hot-loop bindings are localized: attribute/global lookups per cell
    # would dominate on the largest tests.
    wall = WALL
    g[start] = wall
    q = [start]
    append = q.append
    head = 0
    d = 0
    while head < len(q):
        d += 1
        stop = len(q)
        while head < stop:
            i = q[head]
            head += 1
            n = i - 1
            if g[n] != wall:
                if n == target:
                    return d
                g[n] = wall
                append(n)
            n = i + 1
            if g[n] != wall:
                if n == target:
                    return d
                g[n] = wall
                append(n)
            n = i - w
            if g[n] != wall:
                if n == target:
                    return d
                g[n] = wall
                append(n)
            n = i + w
            if g[n] != wall:
                if n == target:
                    return d
                g[n] = wall
                append(n)
    return -1


def main():
    in_path = None
    try:
        for name in os.listdir('/input'):
            if name.endswith('.in'):
                in_path = '/input/' + name
                break
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, 'rb') as f:
            data = f.read()
        answers = solve_batch(data)
        case_id = os.path.basename(in_path)[:-3]
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + case_id + '.out', 'wb') as f:
            f.write(('\n'.join(map(str, answers)) + '\n').encode())
    else:
        data = sys.stdin.buffer.read()
        answers = solve_batch(data)
        sys.stdout.write('\n'.join(map(str, answers)))
        if answers:
            sys.stdout.write('\n')


if __name__ == '__main__':
    main()
