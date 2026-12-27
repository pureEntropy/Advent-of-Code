list = open('/Users/fcrane/dev/GNOSIS/AOC2026/input').read().splitlines()

counts = {}

for num in list:
    if num in counts:
        counts[num] += 1
        continue

    counts[num] = 1


def part1():
    top3 = sorted(counts, key=counts.get, reverse=True)[:3]
    
    print(int(top3[0]) * int(top3[1]) * int(top3[2]))


def part2():
    bottom3 = sorted(counts, key=counts.get)[:3]

    print(int(bottom3[0]) * int(bottom3[1]) * int(bottom3[2]))


if __name__ == '__main__':
    part1()
    part2()