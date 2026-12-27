arr1 = [10,6,14,13,25]
arr2 = [6,13,14,25,10]
same = True

if len(arr1) != len(arr2):
    same = False

else :
    for i in range(len(arr1)):
        if arr1[i] != arr2[i] :
            same = False
            break

if same :
    print(" array is same ")

else :
    print("array is not same ")

    