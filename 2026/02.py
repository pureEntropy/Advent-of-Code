instructions = open('/Users/fcrane/dev/GNOSIS/AOC2026/input').read()

def get_distance(ins):

    last_instruction = 'r'
    distance = 0

    r_DISTANCE = {
        'r': 6,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    o_DISTANCE = {
        'r': 5,
        'o': 6,
        'y': 1,
        'g': 2,
        'b': 3,
        'v': 4
    }

    y_DISTANCE = {
        'r': 4,
        'o': 5,
        'y': 6,
        'g': 1,
        'b': 2,
        'v': 3
    }

    g_DISTANCE = {
        'r': 3,
        'o': 4,
        'y': 5,
        'g': 6,
        'b': 1,
        'v': 2
    }

    b_DISTANCE = {
        'r': 2,
        'o': 3,
        'y': 4,
        'g': 5,
        'b': 6,
        'v': 1
    }

    v_DISTANCE = {
        'r': 1,
        'o': 2,
        'y': 3,
        'g': 4,
        'b': 5,
        'v': 6
    }

    for instruction in ins:
        match last_instruction:
            case 'r':
               distance += r_DISTANCE.get(instruction)
            case 'o':
                distance += o_DISTANCE.get(instruction)
            case 'y':
                distance += y_DISTANCE.get(instruction)
            case 'g':
                distance += g_DISTANCE.get(instruction)
            case 'b':
                distance += b_DISTANCE.get(instruction)
            case 'v':
                distance += v_DISTANCE.get(instruction)

        last_instruction = instruction

    return distance


def part1():
    print(get_distance(instructions))


def part2():
    rearranged = []

    for letter in ['r', 'v', 'b', 'g', 'y', 'o']:
        rearranged += letter * instructions.count(letter)

    print(get_distance(rearranged))


if __name__ == '__main__':
    part1()
    part2()