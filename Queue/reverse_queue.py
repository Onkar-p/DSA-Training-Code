n = int(input())

queue = [0]*n
stack = [0]*n
top = -1 

for i in range(n):
    queue[i] = int(input("Enter Element "))


for i in range(n):
    top +=1
    stack[top] = queue[i]

for i in range (n):
    queue [i] = stack[top]
    top -= 1 

for i in range(n):
    print(queue[i]," ")