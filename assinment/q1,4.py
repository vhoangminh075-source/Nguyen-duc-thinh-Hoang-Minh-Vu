def count_strings_containing_s(n, s="ab"):
    if len(s) > n:
        return 0
    if len(s) == 0:
        return 0

    total_all = 1
    for i in range(n):
        total_all *= 3

    if s == "ab":
        ends_in_a = [0] * (n + 1)
        ends_not_a = [0] * (n + 1)

        ends_in_a[1] = 1 
        ends_not_a[1] = 2 

        for i in range(2, n + 1):
            ends_in_a[i] = ends_in_a[i-1] + ends_not_a[i-1]
            ends_not_a[i] = ends_in_a[i-1] + 2 * ends_not_a[i-1]

        no_s = ends_in_a[n] + ends_not_a[n]
        return total_all - no_s

    return "Function only supports s='ab' for now."

print(count_strings_containing_s(3, "ab"))