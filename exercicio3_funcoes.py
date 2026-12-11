tax = 0.7

def soma_imposto():
    custo = float(input("Qual o valor do seu produto? "))
    total = custo + (custo * tax)
    return f"O valor final com imposto é de {total:.2f}"

print(soma_imposto())
