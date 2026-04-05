import math

n = int(input("Вкажіть значення n: "))
x = float(input("Вкажіть значення x: "))

def f_trigonometry(n, x):
    if n == 1:
        return math.sin(x) * math.cos(x)
    if n == 2:
        return math.sin(x**2) + math.cos(x)
    else:
        return 1 - math.sin(x)
    
print(f_trigonometry(n, x))