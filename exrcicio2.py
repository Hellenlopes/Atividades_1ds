def lista1():
    lista = []

    while True:
        num = input("Digite um número (00 para sair): ")

        if num == "00":
            break

        lista.append(int(num))

    if lista:
        maximo = max(lista)
        print("Maior número:", maximo)
    else:
        print("Nenhum número foi inserido.")

lista1()

