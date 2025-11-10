num1=int(input("Enter a number: "))
num2=int(input("Enter second number: "))
num3=int(input("Enter a third number: "))

if num1<num2<num3:
    print(f"{num3}is greater than{num1}")
    print(f"{num3}is greater than{num2}")
    print(f"{num2} is greater than{num1}")

elif num2>num3>num1:
    print(f"{num3}is greater than{num2}")
    print(f"{num3}is greater than{num3}")
    print(f"{num2} is greater than{num1}")

else:
    print(f"{num3}is greater than{num1}")
    print(f"{num3}is greater than{num2}")
    print(f"{num2} is greater than{num1}")


