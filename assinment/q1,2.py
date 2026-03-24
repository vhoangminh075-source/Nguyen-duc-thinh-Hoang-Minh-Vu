def previous_string(s):
    if not s: return ""
    
    chars = list(s)
    n = len(chars)
    i = n - 1
    
    while i >= 0:
        if chars[i] == 'c':
            chars[i] = 'b'
            return "".join(chars)
        elif chars[i] == 'b':
            chars[i] = 'a'
            return "".join(chars)
        else: # chars[i] == 'a'
            chars[i] = 'c'
            i -= 1
            
    return "c" * (n - 1)
print(previous_string("baaa"))
print(previous_string("ccc"))