servers = [
    {"name": "web01", "os": "Windows", "cpu": 45, "ram_gb": 16, "env": "prod"},
    {"name": "web02", "os": "Windows", "cpu": 82, "ram_gb": 16, "env": "prod"},
    {"name": "db01", "os": "Linux", "cpu": 91, "ram_gb": 64, "env": "prod"},
    {"name": "app01", "os": "Linux", "cpu": 30, "ram_gb": 32, "env": "dev"},
    {"name": "app03", "os": "Windows", "cpu": 30, "ram_gb": 32, "env": "dev"},
    {"name": "app04", "os": "Linux", "cpu": 30, "ram_gb": 32, "env": "prod"},
]


def filter_by(items, key, value):
    return [s for s in items if s[key] == value]


def average(items, key):
    return sum(s[key] for s in items) / len(items)


for s in servers:
    print(f"{s['name']:<8} {s['os']:<8} CPU {s['cpu']}%  RAM {s['ram_gb']} GB")

linux = filter_by(servers, "os", "Linux")
print(f"Linux servers: {[s['name'] for s in linux]}")
print(f"Average CPU: {average(servers, 'cpu'):.1f}%")

busiest = max(servers, key=lambda s: s["cpu"])
print(f"Busiest server: {busiest['name']} at {busiest['cpu']}%")