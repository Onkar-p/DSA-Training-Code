n = int(input("Enter number of elements: "))

arr = []


sum = 0
mul = 1

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)
    sum += num
    mul *= num 

curr_sum = sum
curr_mul = 1

for i in range(n):
    curr_sum -= arr[i]
    print(curr_sum)

print("Forward Multipliaction ")
for i in range(n):
    curr_mul *= arr[i]
    print(curr_mul)