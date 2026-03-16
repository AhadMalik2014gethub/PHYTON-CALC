print("Simple Calculator")
print("MY NAME IS ABDULAHADMALIK")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("+  for Addition")
print("-  for Subtraction")
print("*  for Multiplication")
print("/  for Division")
print("&  for Percentage")

op = input("Enter operation: ")

if op == "+":
    print("Answer:", num1 + num2)

elif op == "-":
    print("Answer:", num1 - num2)

elif op == "*":
    print("Answer:", num1 * num2)

elif op == "/":
    print("Answer:", num1 / num2)

elif op == "&":
    print("Answer:", (num1 / num2) * 100, "&")

else:
    print("Invalid operation")
