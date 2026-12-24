a = int(input("Enter num 1: "))
b = int(input("Enter num 2: "))
c = int(input("Enter num 3: "))

avg = (a + b + c) / 3
print("avg = ", avg)

if avg > a and avg > b and avg > c:
    print("Average is higher than ", (a,b,c))
elif avg > a and avg > b:
    print("Average is higher than ", (a,b))
elif avg > a and avg > c:
    print("Average is higher than ", (a,c))
elif avg > b and avg > c:
    print("Average is higher than ", (b,c))
elif avg > a:
    print("Average is higher than ", (a))
elif avg > b:
    print("Average is higher than ", (b))
elif avg > c:
    print("Average is higher than ", (c))
else:
    print("invalid input")