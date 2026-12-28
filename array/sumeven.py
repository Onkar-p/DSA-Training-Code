def sumeven(number) :
    total =0

    for num in number:
        if num % 2 == 0: 
            total += num 


    return total

number = [1,2,3,4,5,6,8]
print(f"sum of even number : {sumeven(number)}")
