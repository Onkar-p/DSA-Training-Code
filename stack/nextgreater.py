arr = [4, 5, 2, 10, 8]

n = len(arr)

for i in range(n):
    nge = -1

    for j in range(i + 1, n):
        if arr[j] > arr[i]:
            nge = arr[j]
            break

    print(nge, end=" ")