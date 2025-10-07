n = int(input("n = "))
nb = 1
reste = n // 2

while (reste != 0):
    reste = reste // 2
    nb = nb + 1

print(f"nb = {nb}")
