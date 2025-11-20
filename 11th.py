n = int(input())

for _ in range(n):
    SH, SM, EH, EM = map(int, input().split())

    start = SH * 60 + SM
    end = EH * 60 + EM

    duration = end - start

    hh = duration // 60
    mm = duration % 60

    print(hh, mm)
