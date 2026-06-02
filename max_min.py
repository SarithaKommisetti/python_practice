def check_max_min(ls):
    return f'Maximum element:{max(ls)},Minimum element:{min(ls)}'
    pass 
ls=list(list(map(int,input().split())))
res=check_max_min(ls)
print(res)