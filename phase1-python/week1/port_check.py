common_ports = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3389: "RDP",
    445: "SMB",
}

try:
    port = int(input("Enter a port number: "))

    if port < 0 or port > 65535:
        print("Invalid port. Ports are 0 to 65535")
    else:
        if port < 1024:
            print(f"Port {port} is a well-known port")
        elif port < 49152:
            print(f"Port {port} is a registered port")
        else:
            print(f"Port {port} is a dynamic/private port")

        if port in common_ports:
            print(f"Service: {common_ports[port]}")
        else:
            print("Service: not in my common ports list")
except ValueError:
    print("Please enter a number")