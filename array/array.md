rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

arr = []

# Create 2D list
for i in range(rows):
    row = [0] * cols
    arr = arr + [row]

# Take input
for i in range(rows):
    for j in range(cols):
        arr[i][j] = int(input("Enter element: "))

# Display list
for i in range(rows):
    for j in range(cols):
        print(arr[i][j], end=" ")
    print()

# Search element
search = int(input("Enter element to search: "))

found = False

for i in range(rows):
    for j in range(cols):
        if arr[i][j] == search:
            print("Element found at position:", i, j)
            found = True

if found == False:
    print("Element not found")



size = int(input(""))
arr = [0]*size

for i in range(size):
    arr[i]=int(input())



    #sorting (bubble)
for i in range(size):
    for j in range(0, size - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp


for i in range(0,size,):
     
          print(arr[i])
