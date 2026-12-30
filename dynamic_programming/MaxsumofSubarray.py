def windowSum(arr, k):

    windowsum = 0

    for i in range(k):
        windowsum += arr[i]

    maxsum = windowsum

    
    for i in range(k, n):

        windowsum = windowsum + arr[i] - arr[i-k]

        if windowsum > maxsum:
            maxsum = windowsum

    print("Maximum Sum:", maxsum)


n = int(input("Enter array Size: "))

arr = [0] * n

for i in range(n):
    arr[i] = int(input("Element: "))

k = int(input("Enter window Size: "))

windowSum(arr, k)