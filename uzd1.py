a = None
sar = [15, 1, 17, 12, 7, 6, 9, 3, 13, 5, 14, 19, 20, 2, 10, 11, 4, 16, 18, 8]
augstums = sar[0]
for x in range(0, len(sar)):
    print("x",x, sar[x])
    i = 1
    for y in range(x-1,-1,-1):
        print("y",y, sar[y])
        if sar[x] < sar[y]:
            augstums += sar[x]
            break
        elif sar[x] > sar[y] and augstums > sar[x]:
            c = sar[y]
            if sar[x] > sar[y-i]:
                c += sar[y-i]
                i += 1
            else:
                augstums -= c+sar[x]
        elif sar[x] > sar[y] and augstums < sar[x]:
            augstums = sar[x]
        i += 1
print(augstums)