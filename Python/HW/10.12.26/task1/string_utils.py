def up(t):
    return t.upper()

def ch(t):
    return len(t)

def pal(word):
    cl = word.lower().re(" ")
    return cl[::-1] == cl
