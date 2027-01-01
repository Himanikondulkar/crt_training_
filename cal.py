class calculator:
    def add(self, a, b):
        print(a + b)

    def subtract(self, a, b):
        print(a - b)

    def multiply(self, a, b):
        print(a * b)

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        print(a / b)

c1 = calculator()
c2 = calculator()

print(c1.add(5, 3))
print(c1.subtract(5, 3))
print(c1.multiply(5, 3))
print(c1.divide(5, 3))

print(c2.add(10, 7))
print(c2.subtract(10, 7))
print(c2.multiply(10, 7))
print(c2.divide(10, 5))


