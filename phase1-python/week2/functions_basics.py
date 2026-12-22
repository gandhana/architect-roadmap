def format_size(gb):
    if gb >= 1024:
        return f"{gb / 1024:.1f} TB"
    return f"{gb} GB"


def check_cpu(cpu):
    if cpu >= 90:
        return "CRITICAL"
    elif cpu >= 70:
        return "WARNING"
    else:
        return "OK"


print(format_size(2048))
print(format_size(500))
print(check_cpu(45))
print(check_cpu(75))
print(check_cpu(95))