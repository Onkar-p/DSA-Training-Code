s = input("Enter a string: ")

special = ""
normal = ""

for ch in s:
    if not ch.isalnum():
        special += ch
    else:
        normal += ch

result = special + normal

print(result)