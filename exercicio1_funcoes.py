def calculo_area_circulo(r):
   return r ** 2 * 3.14
def calculo_area_triangulo(Base,Altura):
   return Base * Altura /2
def calculo_area_retangulo(base,altura):
   return base * altura

print("calculo das figuras geometricas")

print("digite 1 para circulo")
print("digite 2 para triangulo")
print("digite 3 para retangulo")


print("qual figura deseja calcular?")

opçao = int(input("escolher a area:"))
if opçao == 1:
   raio = float (input("insira o raio"))
   print(calculo_area_circulo(raio))
elif opçao == 2:
   Base = float (input("insira a base"))
   Altura = float(input("insira altura"))
   print(calculo_area_triangulo(Base,Altura))
elif opçao == 3:
   base = float (input("insira a base"))
   altura = float (input("insira a altura"))
   print(calculo_area_retangulo(base,altura))

else:
   print("opçao invalida")