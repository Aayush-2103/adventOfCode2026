from collections import Counter

def solvePart1(inputStr: str) -> int:
    inputStr = inputStr.split()
    arr = [int(val) for i,val in enumerate(inputStr)]
    freq = sorted(Counter(arr).items(), key=lambda x:-x[1])[:3]

    return freq[0][0]*freq[1][0]*freq[2][0]

def solvePart2(inputStr: str) -> int:
    inputStr = inputStr.split()
    arr = [int(val) for i,val in enumerate(inputStr)]
    freq = sorted(Counter(arr).items(), key=lambda x:x[1])[:3]

    return freq[0][0]*freq[1][0]*freq[2][0]

s = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''
print(solvePart1(s))
print(solvePart2(s))