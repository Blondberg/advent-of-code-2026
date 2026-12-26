from collections import Counter

from util import get_input

lines = list(map(int, get_input("1.txt")))


def v1():
    freq = {}

    for line in lines:
        freq[line] = freq.get(line, 0) + 1

    freq_sort = sorted(freq.items(), key=lambda item: item[1], reverse=True)

    print(int(freq_sort[0][0]) * int(freq_sort[1][0]) * int(freq_sort[2][0]))

    freq_sort = sorted(freq.items(), key=lambda item: item[1])

    print(int(freq_sort[0][0]) * int(freq_sort[1][0]) * int(freq_sort[2][0]))


def v2_1():

    [x, y, z, *_k] = sorted(
        Counter(lines).items(), key=lambda item: item[1], reverse=True
    )

    print(x[0] * y[0] * z[0])


def v2_2():

    [x, y, z, *_k] = sorted(
        Counter(lines).items(), key=lambda item: item[1], reverse=False
    )

    print(x[0] * y[0] * z[0])


v1()
v2_1()
v2_2()
