def solve():
    p1 = int(input())
    p2 = int(input())
    p3 = int(input())
    q = int(input())
    e = int(input())
    r = int(input())

    x = (e - r - p1 - p2 - p3 + 2 * q) // 3 #finding once problem employee
    solved_first = x + p1 + p3 - q
  
    solved_exactly_one = 3 * x

    print(solved_first)
    print(solved_exactly_one)

solve()

