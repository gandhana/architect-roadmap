try:
    port = int(input("Enter a port number: "))

    if port < 0 or port > 65535:
        print("Invalid port. Ports are 0 to 65535")
    elif port < 1024:
        print(f"Port {port} is a well-known port")
    elif port < 49152:
        print(f"Port {port} is a registered port")
    else:
        print(f"Port {port} is a dynamic/private port")
except ValueError:
    print("Please enter a number")