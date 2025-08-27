def add(P, Q):
    return P+Q
def subtract(P, Q):
    return P-Q
def multiply(P, Q):
    return P*Q
def divide(P, Q):
    return P/Q
print("Please select the operation.")
print("a.add")
print("b.subtract")
print("c.multiply")
print("d.divide")
choice=input("Please enter choice letter:")
n1=float(input("Please enter the first number:"))
n2=float(input("Please enter the second number:"))
if choice=='a':
    print(n1, "+", n2, "=", add(n1,n2))
elif choice=='b':
    print(n1, "-", n2, "=", subtract(n1,n2))
elif choice=='c':
    print(n1, "*", n2, "=", multiply(n1,n2))
elif choice=='d':
    print(n1, "/", n2, "=", divide(n1,n2))
else:
    print("This is an invalid input")