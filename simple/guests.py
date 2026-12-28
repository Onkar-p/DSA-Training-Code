T = int(input())
E = [int(input()) for i in range(T)] 
L = [ int(input()) for i in range(T)] 

current = 0
max = 0

for i in range(T) :

    current += E[i] - L[i]
    if current > max :
        max =current


print(max)
