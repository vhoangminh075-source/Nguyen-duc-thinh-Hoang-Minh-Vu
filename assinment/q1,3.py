def count_behind_same_length(s):
    n = len(s)
    if n == 0:
        return 0
    
    total_strings = 1
    for i in range(n):
        total_strings *= 3
    
    current_place = 0
    vt = {'a': 0, 'b': 1, 'c': 2}
    
    for char in s:
        current_place = current_place * 3 + vt[char]
    
    return (total_strings - 1) - current_place

print(count_behind_same_length("aaa"))
print(count_behind_same_length("abcc"))

