# Check whether a number entered by the user is greater than 50 or not.
# If it is greater than 50, check whether it is odd or even.

num = int(input("Enter an integer: "))
if num > 50:
    if num%2 == 0:
        print(f"{num} is greater than 50 and even")
    else:
        print(f"{num} is greater than 50 and odd")
else:
    print(f"{num} is less than or equal to 50")