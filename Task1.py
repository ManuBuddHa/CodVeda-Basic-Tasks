class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def addition(self):
        return self.num1 + self.num2

    def subtraction(self):
        return self.num1 - self.num2

    def multiplication(self):
        return self.num1 * self.num2

    def division(self):
        try:
            return self.num1 / self.num2
        except ZeroDivisionError:
            return "Division By Zero is Not Possible"


try:
    num1 = int(input("Enter First Number : "))
    num2 = int(input("Enter Second Number : "))
    operation = int(
        input(
            "1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\nChoose Operation to Perform (1/2/3/4) : "
        )
    )
    calc = Calculator(num1, num2)

    if operation == 1:
        print(calc.addition())
    elif operation == 2:
        print(calc.subtraction())
    elif operation == 3:
        print(calc.multiplication())
    elif operation == 4:
        print(calc.division())
    else:
        print("Invalid Input")
except ValueError:
    print("Invalid Input")