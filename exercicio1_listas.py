numeros = []
for i in range(4):
    numero = int(input("Insira um numero inteiro: "))
    numeros.append(numero)

pares = 0
impares = 0

for numero in numeros:
    if numero %2 == 0:
        pares = pares + 1

    else:
        impares = impares + 1

print("quantidade de pares: ", pares)
print("quantidade de impares: ", impares)

