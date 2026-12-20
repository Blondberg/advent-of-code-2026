with open("1.txt", "r") as f:
    lines = [line.rstrip("\n") for line in f]

freq = {}
for line in lines:
    freq[line] = freq.get(line, 0) + 1

freq_sort = sorted(freq.items(), key=lambda item: item[1], reverse=True)

print(int(freq_sort[0][0]) * int(freq_sort[1][0]) * int(freq_sort[2][0]))

freq_sort = sorted(freq.items(), key=lambda item: item[1])

print(int(freq_sort[0][0]) * int(freq_sort[1][0]) * int(freq_sort[2][0]))
