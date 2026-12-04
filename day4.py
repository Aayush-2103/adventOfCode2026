def solvePart1(s: list[str]) -> int:
    result = 0

    for val in s:
        length = len(val)

        for d in range(1, length+1):
            okay = True
            have = {i:set() for i in range(d)}
            for i in range(length):
                have[i%d].add(val[i])

            for value in have.values():
                value.discard('?')
                if len(value) > 1:
                    okay = False
            
            if okay:
                result += d
                break

    return result

def solvePart2(s: list[str]) -> int:
    result = 0
    
    val = ''.join(s)
    length = len(val)

    for d in range(1, length+1):
        okay = True
        have = {i:set() for i in range(d)}
        for i in range(length):
            have[i%d].add(val[i])

        for value in have.values():
            value.discard('?')
            if len(value) > 1:
                okay = False
        
        if okay:
            result += d
            break

    return result

s = '''
    rro??
    ?g
    ?g???
    ??r?????
    ??g?
    ??
    yy?v?o
    ???v
    b?g??
    ?y??v?or
    ????r?o
    ??
    ?????
    ?r??v?r
    '''
print(f"Part1 -> {solvePart1(s.split())}")
print(f"Part2 -> {solvePart2(s.split())}")