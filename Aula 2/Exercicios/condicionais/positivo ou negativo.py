
#11) Faça um programa que receba um número inteiro do usuário e informe se este

#número é positivo ou negativo.

print("BEM VINDO")

valor= int(input("DIGITE UM NÚMERO INTEIRO (positivo/negativo): "))

if valor<0:
    print(f"{valor} é um número negativo")
else:
    print(f"{valor} é um numero positivo")