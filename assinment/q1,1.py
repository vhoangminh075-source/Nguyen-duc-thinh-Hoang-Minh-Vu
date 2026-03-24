def next_string(s):
    chars = list(s)
    n = len(chars)
    for i in range(n - 1, -1, -1):
        if chars[i] == 'a':
            chars[i] = 'b'
            return "".join(chars)
        elif chars[i] == 'b':
            chars[i] = 'c'
            return "".join(chars)
        else:
            chars[i] = 'a'
    return "a" * (n +1)
print(next_string("aaa"))
print(next_string("bccc"))
print(next_string("ccc"))