gb = float(input("Enter size in GB: "))

mb = gb * 1024
tb = gb / 1024

print(f"{gb} GB = {mb:.0f} MB")
print(f"{gb} GB = {tb:.4f} TB")