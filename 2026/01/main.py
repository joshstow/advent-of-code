"""
@author: github.com/joshstow
"""

# Open puzzle input file
with open("puzzle_input.txt", "r") as f:
    # Split file contents into list by new lines
    ids = [int(x) for x in f.read().split("\n")]

def part1(ids):
    freq = {}
    for x in ids:
        if x in freq:
            freq[x] += 1

        else:
            freq[x] = 1

    freq_sorted = sorted(freq.items(), key=lambda y: y[1], reverse=True)
    top_3 = freq_sorted[0:3]
    (a, _), (b, _), (c, _) = top_3
    
    return a * b * c

def part2(ids):
    freq = {}
    for x in ids:
        if x in freq:
            freq[x] += 1

        else:
            freq[x] = 1

    freq_sorted = sorted(freq.items(), key=lambda y: y[1])
    top_3 = freq_sorted[0:3]
    (a, _), (b, _), (c, _) = top_3
    
    return a * b * c

if __name__ == "__main__":
    answer1 = part1(ids)
    print(f"Answer 1: {answer1}")

    answer2 = part2(ids)
    print(f"Answer 2: {answer2}")