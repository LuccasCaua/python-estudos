# a) Multiplicação
num1 = float(input("6: "))
num2 = float(input("7: "))
multiplicacao = num1 * num2
print("a) Multiplicação:", multiplicacao)

# b) Média de cinco números
n1 = float(input("\n3: "))
n2 = float(input("2: "))
n3 = float(input("6: "))
n4 = float(input("4: "))
n5 = float(input("7: "))
media = (n1 + n2 + n3 + n4 + n5) / 5
print("b) Média:", media)

# c) Preço com 8% de imposto
preco = float(input("\n100: "))
preco_final = preco + (preco * 0.08)
print("c) Preço final:", preco_final)

# d) Subtração
a = float(input("\n15: "))
b = float(input("9: "))
subtracao = a - b
print("d) Subtração:", subtracao)

# e) IMC
peso = float(input("\n74 (kg): "))
altura = float(input("1.75 (m): "))
imc = peso / (altura ** 2)
print("e) IMC:", round(imc, 2))

# f) Celsius para Fahrenheit
celsius = float(input("\n30: "))
fahrenheit = (celsius * 9/5) + 32
print("f) Fahrenheit:", fahrenheit)

# g) Salário
horas = float(input("\n40: "))
valor_hora = float(input("20: "))
salario = horas * valor_hora