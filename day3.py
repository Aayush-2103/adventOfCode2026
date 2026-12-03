def solvePart1(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0])

    result = 0
    for i in range(rows):
        for j in range(cols):

            if grid[i][j] == '#':
                dist = min(rows-i, cols-j)
                for d in range(1, dist):
                    topRight = grid[i][j+d]
                    bottomLeft = grid[i+d][j]
                    bottomRight = grid[i+d][j+d]

                    if topRight=='#' and bottomLeft=='#' and bottomRight=='#':
                        result += 1

    return result

def solvePart2(grid: list[str]) -> int:
    rows, cols = len(grid), len(grid[0])
    trees = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == '#']
    tree_set = set(trees)
    squares = set()

    def in_bounds(r: int, c: int) -> bool:
        return 0 <= r < rows and 0 <= c < cols

    for r1, c1 in trees:
        for r2, c2 in trees:
            if (r1, c1) == (r2, c2):
                continue

            dr = r2 - r1
            dc = c2 - c1

            # 90 degree clockwise rotation
            r3, c3 = r2 - dc, c2 + dr
            r4, c4 = r1 - dc, c1 + dr

            if in_bounds(r3, c3) and in_bounds(r4, c4):
                if (r3, c3) in tree_set and (r4, c4) in tree_set:
                    corners = tuple(sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)]))
                    squares.add(corners)

    return len(squares)


if __name__ == '__main__':
    s = '''
        .##..
        .##.#
        .....
        #.##.
        ..##.
        '''

    grid = s.split()

    print(f"Part1 -> {solvePart1(grid)}")
    print(f"Part2 -> {solvePart2(grid)}")