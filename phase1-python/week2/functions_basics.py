def gb_to_mb(gb):
    return gb * 1024


def is_high(value, threshold=70):
    return value > threshold


def describe_server(name, env="prod"):
    return f"Server {name} is in {env}"


print(gb_to_mb(2))
print(is_high(91))
print(is_high(70, threshold=60))
print(describe_server("web01"))
print(describe_server("db01", env="dev"))