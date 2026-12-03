n = int(input()) 
cik_k = input().split()
gar_l = [int(x) for x in cik_k]
gar = 0
plat = 0
garums = 0
platums = 0
i = 0
for x in gar_l:
    for i in reversed(range(i)):
        x2 = gar_l[i]
        if x2 > platums and x2 < garums:
            platums = x2
        elif x2 < garums and x2 < platums:
            garums += x2
            platums = x2
        else:
            garums = x2
            platums = x2
    if x < gar and x < plat:
        gar += x
        plat = x
    elif x < gar and x > plat:
        platums = x
    else:
        gar = x
        plat = x
    i += 1
print(gar)