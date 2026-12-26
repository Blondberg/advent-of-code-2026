from collections import Counter

from util import get_input

program = get_input("2.txt")[0]
waypoints = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def v1_1():
    total_distance = 0
    current = "r"
    for waypoint in program:
        diff = waypoints[waypoint] - waypoints[current]
        if diff == 0:
            total_distance += 6
        elif diff > 0:
            total_distance += diff
        else:
            total_distance += 6 + diff

        current = waypoint

    return total_distance


def v1_2():
    freq = dict(Counter(program).items())
    letters = "rvbgyo"
    current = "r"
    total_distance = 0
    for letter in letters:
        count = freq.get(letter, 0)

        if count > 0:
            total_distance += (count - 1) * 6
            diff = waypoints[letter] - waypoints[current]
            if diff == 0:
                total_distance += 6
            elif diff > 0:
                total_distance += diff
            else:
                total_distance += 6 + diff

            current = letter

    return total_distance


print(v1_1())
print(v1_2())
