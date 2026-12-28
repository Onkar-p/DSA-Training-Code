def reverse_num(n):
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    return reverse


def check_palindrome(n):
    return n == reverse_num(n)


num = int(input("Enter a number: "))

while True:

    if check_palindrome(num):
        print(num)
        break

    rev = reverse_num(num)
    num = num + rev