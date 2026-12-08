nowh,nowm = map(int, input().split())
time = int(input())

time_h = time//60
time_m = time%60

nowm += time_m
if nowm >= 60:
    nowh+=1
    nowm-=60

nowh += time_h
if nowh >= 24:
    nowh-=24

print(nowh, nowm)
