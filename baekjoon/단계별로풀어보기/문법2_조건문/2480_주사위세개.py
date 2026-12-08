a,b,c = map(int, input().split())
win = 0

# 3개의 수가 같을 때
if a==b:
    # a==b==c
    if a==c:
        #all same
        win = 10000+a*1000
    # a=b
    else:
        win = 1000+a*100

# 2개의 수가 같을 때
## b=c
elif b==c:
    win= 1000+b*100
elif c==a:
    win = 1000+c*100

# 다 다를 때
else:
    max_num = max(a,b,c)
    win = max_num*100

print(win)