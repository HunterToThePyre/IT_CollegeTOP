import random

def int(s, e):
    return random.ra(s, e)

def lis(c):
    r = []
    for _ in range(c):
        n = random.ra(1, 100)
        r.append(n)
    return r

def shuf(i):
    random.shuffle(i)
    return i
