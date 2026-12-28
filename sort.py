##6.5 LPA 

size = int(input("Enter Size"))

if size < 2 :
    print("Invailds Output ")
    

else :
    arr = [0]*size 
    for i in range(size):
        arr[i] = int(input("enter element "))

    #sorting (bubble)
    for i in range(size):
        for j in range(0, size - i - 1):
            if arr[j] > arr[j + 1]:
                temp = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = temp

    

    smallest = arr[0]
    second_smallest = -1
    found = False

    
    for i in range(1, size):
        if arr[i] != smallest:
            second_smallest = arr[i]
            found = True
            break

    if found:
        print(smallest, second_smallest)
    else:
        print("Equal")