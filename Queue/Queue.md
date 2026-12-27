def solve():
  # Read inputs in the order shown in the example: p1, p2, p3, q, e, r
  p1 = int(input())
  p2 = int(input())
  p3 = int(input())
  q = int(input())
  e = int(input())
  r = int(input())

  # Calculate x (employees solving only 1 specific problem)
  x = (e - r - p1 - p2 - p3 + 2 * q) // 3

  # 1. Employees who solved the first problem
  solved_first = x + p1 + p3 - q

  # 2. Employees who solved exactly one of the 3 problems
  solved_exactly_one = 3 * x

  print(solved_first)
  print(solved_exactly_one)


if __name__ == "__main__":
  solve()

  n = int(input())

if n < 2:
    print("Invalid Input")
else:
    # Step 1: Read N numbers using a basic loop
    arr = []
    for i in range(n):
        num = int(input())
        arr.append(num)

    # Step 2: Sort the list in ascending order (Bubble Sort)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp

    # Step 3: Find the smallest and second smallest distinct values
    smallest = arr[0]
    second_smallest = -1
    found = False

    for i in range(1, n):
        if arr[i] != smallest:
            second_smallest = arr[i]
            found = True
            break

    # Step 4: Print the result
    if found:
        print(smallest, second_smallest)
    else:
        print("Equal")