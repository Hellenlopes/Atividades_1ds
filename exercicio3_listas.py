palavras = []
maior_palavra = 0
for i in range(4):
    palavra = input("Insira uma palavra: ")
    palavras.append(palavra)
maior_palavra = palavra
for palavra in palavra:
    if len(palavra) > len(maior_palavra):
        maior_palavra = palavra

print("Palavras inseridas: ")
print("A maior palavra e: ", maior_palavra)
print("Quantidades de letras: ",len(maior_palavra))