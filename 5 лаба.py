import math 

X = int(input("Введите X: "))
N = int(input("Введите N: "))

s = 0.0

for k in range(N + 1):
    shag = math.pow(X, k) / math.factorial(k)
    s += shag 

print("Приближённое значение exp(", X ,")=", s)


N = int(input("Введите N: "))
s = 0.0

for k in range(1, N + 1):
    shag = math.pow(k, N + 1 - k)
    s += shag 
print("Сумма =", s)

st_c = 15.0
end_c = 30.0
shag = 1.5
print("C    F")

c = st_c
while c <= end_c:
    f = 1.8 * c + 32 
    print(round(c, 1),        round(f, 1))
    c += shag
