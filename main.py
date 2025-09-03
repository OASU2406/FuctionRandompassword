from utils import random_password as num
try:
    n = int(input("Number for Randompassword "))
    if n > 0:
        print("Your Password: ", num(n))
    else:
        print("Error")
except ValueError as e:
    print("Enter Number Only",e)
