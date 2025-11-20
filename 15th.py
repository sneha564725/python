n = int(input())


def pascal_row(r):
    row = [1]
    for i in range(1, r):
        row.append(row[-1] * (r - i) // i)
    return row

for i in range(1, n + 1):
    row = pascal_row(i)
    print(" ".join(map(str, row)))
