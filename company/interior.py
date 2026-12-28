## 6.5 LPA 
interior = int(input())
exterior = int(input())

total = 0

for i in range(interior):
    area = float(input())
    total += area * 18

for i in range(exterior):
    area = float(input())
    total += area * 12

print("Total estimated Cost :", round(total, 2), "INR")