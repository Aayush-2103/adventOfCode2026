from collections import defaultdict

def solvePart1(lines: list[str]) -> int:
    mapp = defaultdict(set)
        
    for line in lines:
        idx = line.index('-')
        part1 = int(line[:idx])
        part2 = [int(val) for val in line[idx+1:].split(',')]

        for v in part2:
            mapp[part1].add(v)
            mapp[v].add(part1)

    while len(mapp) > 1:
        min_deg = min(len(val) for val in mapp.values())
        if all(len(val) == min_deg for val in mapp.values()):
            break
        outer_layer = [node for node, val in mapp.items() if len(val) < 4]

        for node in outer_layer:
            for neighbor in mapp[node]:
                mapp[neighbor].discard(node)
            del mapp[node]

    return list(mapp.keys())[0]    

def parse_graph(lines: list[str]) -> dict[int, set[int]]:
    mapp = defaultdict(set)
    for line in lines:
        if not line.strip():
            continue    
        idx = line.index('-')
        part1 = int(line[:idx])
        part2 = [int(val) for val in line[idx + 1 :].split(',')]
        for v in part2:
            mapp[part1].add(v)
            mapp[v].add(part1)
    return mapp


def reconstruct_local_grid(mapp: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    corners = [node for node, nbrs in mapp.items() if len(nbrs) == 2]
    start = corners[0]

    pos = {start: (0, 0)}
    grid = {(0, 0): start}

    n1, n2 = list(mapp[start])

    pos[n1] = (0, 1)
    grid[(0, 1)] = n1
    curr = n1
    c = 1
    while len(mapp[curr]) == 3:  
        nxt = next(v for v in mapp[curr] if v not in pos and len(mapp[v]) <= 3)
        c += 1
        pos[nxt] = (0, c)
        grid[(0, c)] = nxt
        curr = nxt
    cols = c + 1

    pos[n2] = (1, 0)
    grid[(1, 0)] = n2
    curr = n2
    r = 1
    while len(mapp[curr]) == 3:  
        nxt = next(v for v in mapp[curr] if v not in pos and len(mapp[v]) <= 3)
        r += 1
        pos[nxt] = (r, 0)
        grid[(r, 0)] = nxt
        curr = nxt
    rows = r + 1

    for r in range(1, rows):
        for c in range(1, cols):
            top_node = grid[(r - 1, c)]
            left_node = grid[(r, c - 1)]
            common = (mapp[top_node] & mapp[left_node]) - set(pos.keys())
            node = common.pop()
            pos[node] = (r, c)
            grid[(r, c)] = node

    return pos


def transform(r: int, c: int, sym_idx: int) -> tuple[int, int]:
    symmetries = [
        (r, c),
        (r, -c),
        (-r, c),
        (-r, -c),
        (c, r),
        (c, -r),
        (-c, r),
        (-c, -r),
    ]
    return symmetries[sym_idx]


def solvePart2(
    lines: list[str], targets: dict[int, tuple[int, int]], query_id: int = 2026) -> str:
    mapp = parse_graph(lines)
    local_pos = reconstruct_local_grid(mapp)

    for sym_idx in range(8):
        offsets = set()
        for node_id, (tx, ty) in targets.items():
            lr, lc = local_pos[node_id]
            tr, tc = transform(lr, lc, sym_idx)
            offsets.add((tx - tr, ty - tc))

        if len(offsets) == 1:
            dx, dy = offsets.pop()
            qr, qc = local_pos[query_id]
            tr, tc = transform(qr, qc, sym_idx)
            return f"{tr + dx},{tc + dy}"

    raise ValueError("No valid orientation found!")


with open("input.txt", "r") as file:
    lines = file.read().splitlines()
    actual_targets = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    print(f"Part1 -> {solvePart1(lines)}")
    print(f"Part2 -> {solvePart2(lines, actual_targets, query_id=2026)}")