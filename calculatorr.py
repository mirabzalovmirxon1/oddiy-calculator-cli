#calculator

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Nolga bo'lish hato")
    return a / b


print("Chiqish = exit")

while True:
    sonkiritish = input(" ")

    if sonkiritish == "exit":
        break

    try:
        a, operator, b = sonkiritish.split()

        a = float(a)
        b = float(b)

        if operator == "+":
            result = add(a, b)
        elif operator == "-":
            result = subtract(a, b)
        elif operator == "*":
            result = multiply(a, b)
        elif operator == "/":
            result = divide(a, b)
        else:
            raise ValueError("Noto'g'ri operator")

        print("oxiri:", result)

    except ValueError as e:
        print("xato:", e)
