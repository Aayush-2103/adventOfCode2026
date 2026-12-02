def solvePart1(instruction: str) -> int:
    color = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    
    result = 0
    currLtr = 'r'
    for i,ltr in enumerate(instruction):
        if ltr == currLtr:
            result += 6
        else:
            if color[ltr] < color[currLtr]:
                result += 6 - (color[currLtr] - color[ltr])
            else:
                result += color[ltr] - color[currLtr]
            currLtr = ltr

    return result

from collections import Counter
from itertools import permutations
def solvePart2(instruction: str) -> int:
    # rearrange instruction
    freq = Counter(instruction)
    present = list(freq.keys())
    bestScore = -1
    bestArrangement = ""
    
    for order in permutations(present):
        candidate = ''.join(c*freq[c] for c in order)
        score = solvePart1(candidate)
        if score > bestScore:
            bestScore = score
            bestArrangement = candidate

    # print(f"Best Arrangement = {bestArrangement}")
    return bestScore

s = "vbgyor"
print(f"Part1 -> {solvePart1(s)}")
print(f"Part2 -> {solvePart2(s)}")