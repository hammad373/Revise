def bigger(a , b):
    if a > b:
        return a
    else:
        return b

x = int(input("Enter First number:"))
y = int(input("Enter second number: "))

print("Bigger number is", bigger(x,y))
