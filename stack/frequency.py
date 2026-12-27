text = input("enter String ")
ch = input("enter char ")

count = 0
for i in range(len(text)):
    if text[i] == ch:
        count += 1

print(count)
