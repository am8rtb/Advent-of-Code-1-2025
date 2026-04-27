def readInstructions(filePath):
    instructions = []
    with open(filePath) as file:
        for line in file:
            line = line.strip()
            direction = line[0]
            steps = int(line[1:])
            instructions.append((direction, steps))
    return instructions


def countFullRotations(instructions):
    position = 50
    fullRotationCount = 0

    for direction, steps in instructions:
        if direction == "R":
            position = (position + steps) % 100
        else:
            position = (position - steps) % 100

        if position == 0:
            fullRotationCount += 1

    return fullRotationCount


def main():
    instructions = readInstructions("input.txt")
    result = countFullRotations(instructions)
    print(result)


if __name__ == "__main__":
    main()
