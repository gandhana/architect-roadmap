def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    else:
        return result
    finally:
        print("Division attempted")


def to_number(text):
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' is not a number")
        return None


print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(to_number("42"))
print(to_number("abc"))