prefix = input("Enter prefix (e.g. srv-web): ")
count = int(input("How many names? "))

with open("generated_servers.txt", "w") as f:
    for i in range(1, count + 1):
        name = f"{prefix}-{i:02d}"
        print(name)
        f.write(name + "\n")

print(f"{count} names saved to generated_servers.txt")