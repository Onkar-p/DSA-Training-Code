
size = int(input())

arr = [0] * size

for i in range(size):
    arr[i] = int(input())


n = int(input())


for i in range(size - 1):

    for j in range(size - i - 1):

        if arr[j] > arr[j + 1]:

            temp = arr[j]
            arr[j] = arr[j + 1]
            arr[j + 1] = temp


print(arr[n - 1],end =" ")
