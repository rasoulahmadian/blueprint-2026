def add(a, b):
      return a + b

def subtract(a, b):
      return a - b

def multiply(a, b):
      return a * b

def divide(a, b):
      return a / b


def calculate(num1, operator, num2):
      if operator == "+":
            return add(num1, num2)
      elif operator == "-":
            return subtract(num1, num2)
      elif operator == "*":
            return multiply(num1, num2)
      elif operator == "/":
            return divide(num1, num2)
      else:
            return "Invalid operator!"


def main():
      while True:
            num1 = float(input("Enter first number: "))
            operator = (input("Enter operator: "))
            num2 = float(input("Enter second number: "))
            result = calculate(num1, operator, num2)
            print(result)
            while True:
                  state = input("Another calculation? (y/n): ").lower()
                  if state == "n":
                        return
                  elif state == "y":
                        break
                  else:
                        print("Invalid")
                  



if __name__ == "__main__":
    main()