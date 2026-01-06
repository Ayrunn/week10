
# 1 Student Grade Program


name = input("Enter student name: ")
score = int(input("Enter test score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

if score >= 60:
    result = "Pass"
else:
    result = "Fail"

print(name, "has", result, "with grade", grade)

print("\n-----------------------------\n")

# 2 Leap Year Checker

year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

print("\n-----------------------------\n")

# 3 Salary Tax Calculator

salary = float(input("Enter your salary: "))

if salary <= 1000:
    tax_rate = 0.20
elif salary <= 2500:
    tax_rate = 0.15
else:
    tax_rate = 0.10

tax = salary * tax_rate
remaining_salary = salary - tax

print(f"Your salary is {salary}, of which {tax} is tax and you take home {remaining_salary}")

print("\n-----------------------------\n")

# 4 Largest of Three Numbers

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

largest = max(num1, num2, num3)

print(f"Between {num1}, {num2} and {num3}, {largest} is the largest number")