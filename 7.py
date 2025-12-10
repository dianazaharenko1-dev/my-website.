x = float(input("Введіть x: "))
y = float(input("Введіть y: "))

if 1 <= x <= 2:
    x = x + 1
    y = 0
else:
    y = y + 1
    x = 0

print("Результат: x =", x, ", y =", y)
