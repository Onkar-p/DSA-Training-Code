## time Complexity is O(N^2)
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

arr = []

# Create rows and columns
for i in range(rows):
    row = [0] * cols
    arr = arr + [row]

for i in range(rows):
    for j in range(cols):
        arr[i][j] = int(input("Enter element: "))

for i in range(rows):
    for j in range(cols):
        print(arr[i][j], end=" ")
    print()

        
key = int(input("Enter Kay "))

found =False 

for i in range(rows):
    for j in range(cols):
        if arr[i][j] == key:
            print("(",i,",",j,")",end=" ")
            found = True

if found == False:
    print("Element not found")

