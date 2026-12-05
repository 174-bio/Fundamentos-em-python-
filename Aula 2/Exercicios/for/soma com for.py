
#21) Faça um programa que receba 15 números inteiros e imprima na tela a somatória dos 15 números.

x= 0

for i in range(15):
    a= float(input(f"Digite {i+1}º número: "))

    x+=a
print(f"A soma é {x}")
