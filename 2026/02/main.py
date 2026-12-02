
"""
@author: github.com/joshstow
"""

COLOUR = {char: i for i, char in enumerate("roygbv")}

NEXT = "rvbgyo" # optimal order
ORDER = {char: i for i, char in enumerate(NEXT)}

# Open puzzle input file
with open("puzzle_input.txt", "r") as f:
    program = f.read().strip()

def part1(program):
    total_distance = 0

    pos = COLOUR['r']
    for instruction in program:
        distance = (COLOUR[instruction] - pos) % 6

        if distance == 0:
            total_distance += 6

        else:
            total_distance += distance

        pos = COLOUR[instruction]

    return total_distance

def part2(program):
    total_distance = 0

    program_sorted = sorted(program, key=ORDER.get)

    pos = COLOUR['r']
    for instruction in program_sorted:
        distance = (COLOUR[instruction] - pos) % 6

        if distance == 0:
            total_distance += 6

        else:
            total_distance += distance

        pos = COLOUR[instruction]

    return total_distance

if __name__ == "__main__":
    answer1 = part1(program)
    print(f"Answer 1: {answer1}")

    answer2 = part2(program)
    print(f"Answer 2: {answer2}")