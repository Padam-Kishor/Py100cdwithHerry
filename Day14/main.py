name = input("Enter your name:")
age = int(input("Enter your age:"))

# Example of if else
print(f"Hi, {name} your age is:", age)
# Conditional operators 
# >, <, >=, <=, ==, !=
# print(a>18)
# print(a<=18)
# print(a==18)
# print(a!=18)

if(age>18):
  print("You can drive")
  print("Yes")
else:
  print("You cannot drive")
  print("No")
  print("Yay!")
print("Done")

# Example of if else
applePrice = 10
budget = 200
if (budget - applePrice > 50):
    print("Alexa, add 1 kg Apples to the cart.")
else:
    print("Alexa, do not add Apples to the cart.")

# Example of if elif else
if age<18:
    print(f"Hello {name} you can not drive")
elif age==18:
    print(f"Hello {name} you can drive after 1 year")
else:
    print(f"Hello {name} you can drive")

# Example of if elif else
num = int(input("Enter the value of num: "))
if (num < 0):
  print("Number is negative.")
elif (num == 0):
  print("Number is Zero.")
elif (num == 999):
  print("Number is Special.")
else:
  print("Number is positive.")

print("I am happy now")

# Example of nested if else
num = int(input("Enter a number: "))
if num >= 0:
    if num == 0:
        print("You entered 0")
    else:
        print("You entered a positive number")
else:
    print("You entered a negative number")


# Example of nested if else
num = int(input("Enter a numer :"))

if num>0:
    print("Number is positive")
    if num%2==0:
        print("Number is even")
    else: 
        print("Number is odd")

elif num<10:
    if num<5:
        print("Number is less than 5")
    else:
        print("Number is greater than 5 but less than 10")
else:
    print("Number is negative")
print("Done")

# Example of nested if else
num = 18
if (num < 0):
    print("Number is negative.")
elif (num > 0):
    if (num <= 10):
        print("Number is between 1-10")
    elif (num > 10 and num <= 20):
        print("Number is between 11-20")
    else:
        print("Number is greater than 20")
else:
    print("Number is zero")