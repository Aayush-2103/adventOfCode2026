from math import isqrt

def solvePart1(seed: str, start: int, length: int) -> str:

    string = seed
    idx = 0
    lenth = 1
    while len(string) <= start+length:
        part = string[idx:lenth+idx]
        string += part[::-1]

        idx += 1
        lenth += 1

    result = string[start-1:start+length-1]
    return result

def solvePart2(seed: str, start: int, length: int) -> str:
    start += 100000000000000
    s0 = len(seed)
    out = []

    for pos in range(start-1, start + length-1):
        p = pos
        while p >= s0:
            k = isqrt(2*(p-s0)) + 1
            offset = s0 + (k-1)*k//2
            if offset > p:
                k -= 1
                offset = s0 + (k-1)*k//2

            d = p-offset
            p = 2*k - 2-d
        out.append(seed[p])

    return "".join(out)

if __name__ == '__main__':
    data = [
        "abcde",
        60,
        8
    ]

    seed = data[0]
    start = data[1]
    length = data[2]

    print(f"Part1 -> {solvePart1(seed, start, length)}")
    print(f"Part2 -> {solvePart2(seed, start, length)}")