
size = int(input("Enter size: "))
arr = [0] * size

for i in range(size):
    arr[i] = int(input())

# Bubble Sort
for i in range(size):
    for j in range(size - i - 1):
        if arr[j] > arr[j + 1]:
            temp = arr[j]
            arr[j] = arr[j + 1]
            arr[j + 1] = temp


for i in range(0, size,2):
    print("\n",arr[i],end="")



    

