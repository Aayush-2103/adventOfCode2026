from collections import deque

def solvePart1(lines: list[str]) -> tuple:
    atGroup = []
    otherGroup = []
    
    for line in lines:
        line = line.strip()
        if 'at' in line:
            atGroup.append(line)
        else:
            otherGroup.append(line)

    lib = {}
    for line in atGroup:
        temp = line.split()
        coordinates = temp[-1].split(',')
        
        label = temp[0]
        x, y = int(coordinates[0]), int(coordinates[1])
        lib[label] = (x, y)

    queue = deque(otherGroup)
    while queue and "SHOVEL" not in lib:
        temp = queue.popleft()
        line = temp.split()
        if 'from' in line:
            currLabel = line[0]
            fromLabel = line[-1]
            coordinates = line[2].split(',')
            dx, dy = int(coordinates[0]), int(coordinates[1])

            if dx==0 and dy==0:
                continue
            elif fromLabel not in lib:
                queue.append(temp)
            else:
                currX, currY = lib[fromLabel]
                newX, newY = currX+dx, currY+dy
                lib[currLabel] = (newX, newY)

        elif "between" in line:
            currLabel = line[0]
            fromLabel1 = line[-1]
            fromLabel2 = line[-3]

            if not (fromLabel1 in lib and fromLabel2 in lib):
                queue.append(temp)
            else:
                currX1, currY1 = lib[fromLabel1]
                currX2, currY2 = lib[fromLabel2]

                diffX, diffY = (currX1-currX2)//2, (currY1-currY2)//2
                newX, newY = currX2+diffX, currY2+diffY
                lib[currLabel] = (newX, newY)

        else:
            print("Something is wrong")
            break

    return lib["SHOVEL"]

with open("input.txt", "r") as file:
    lines = file.read().split('\n')

    print(f"Part1 -> {solvePart1(lines)}")
    # print(f"Part2 -> {solvePart2(lines)}")