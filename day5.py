def performOps(row: list[int], operation: str) -> None:
    for idx in range(len(row)):
        instr = operation[1:-1]

        if instr == "oct":
            value = int(oct(row[idx])[2:])
        
        elif instr == 'bksp':
            if row[idx] > 9:
                value = int(str(row[idx])[:-1])
            else:
                value = 0

        elif instr[0] == '*':
            value = row[idx] * int(instr[1:])

        elif instr[0] == '/':
            value = row[idx] // int(instr[1:])

        elif instr.find('>') != -1:
            partition = instr.find('>')

            value = str(row[idx])
            newVal = value.replace(instr[:partition-1], instr[partition+1:])
            value = int(newVal)

        else:
            value = int(str(row[idx]) + instr)     

        # modification for solvePart2
        if len(str(value)) < 5:
            row[idx] = value             

def solvePart1(s: list[str]) -> int:
    n = len(s)

    # taking 1 button
    result = [0]*6+[3,6,9]

    finalResult = {0,3,6,9}

    # taking 2 buttons
    newResult = []
    for i in range(n):
        temp = result.copy()
        performOps(temp, s[i])
        finalResult = finalResult.union(set(temp))
        newResult.append(temp)

    result = newResult

    # taking 3 buttons
    for i in range(n):
        for row in result:
            temp = row.copy()
            performOps(temp, s[i])
            finalResult = finalResult.union(set(temp))

    return sum(finalResult)

def applyOps(val: int, ops: str) -> int:
    instr = ops[1:-1]

    if instr == 'oct':
        return int(oct(val)[2:])
    if instr == 'bksp':
        return int(str(val)[:-1]) if val>9 else 0
    if instr[0] == '*':
        return val*int(instr[1:])
    if instr[0] == '/':
        return val // int(instr[1:])
    if instr.find('>') > -1:
        idx = instr.index('>')
        first = instr[:idx-1]
        second = instr[idx+1:]

        return int(str(val).replace(first, second))

    return int(instr) if val==0 else int(str(val)+instr)

from collections import deque
def solvePart2(s: list[str]) -> int:
    visited = {0}
    queue = deque([0])

    while queue:
        current = queue.popleft()
        for ops in s:
            next = applyOps(current, ops)
            if 0 <= next <= 9999 and next not in visited:
                visited.add(next)
                queue.append(next)

    return sum(visited)

if __name__ == '__main__':
    s = "[9] [*9] [/2] [1->9] [oct] [bksp]".split()
    
    print(f"Part1 -> {solvePart1(s)}")
    print(f"Part2 -> {solvePart2(s)}")