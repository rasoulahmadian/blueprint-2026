name = input("Enter your Name: ")
major = input("Enter your major: ")
university = input("Enter your university: ")
age = input("Enter your age: ")


print(f"Name: {name}")
print(f"Age: {age}")
print(f"Major: {major}")
print(f"University: {university}")


print("\n here's a simple calculator:")
num1 = float(input("Enter first number: "))

operator = input("Enter operator (+ - * /): ")

num2 = float(input("Enter second number: "))

result = 0

if operator == "*":
      result = num1 * num2
elif operator == "/":
      result = num1 / num2
elif operator == "+":
      result = num1 + num2
elif operator == "-":
      result = num1 - num2
else :
      print("invalid operator")
      exit()

print(f"result: {result}")
