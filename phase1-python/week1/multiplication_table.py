try:
    number = int(input("Enter a number: "))
    for i in range(1, 5):
        print(f"{number} x {i} = {number * i}")
except ValueError:
    print("Please enter a whole number")