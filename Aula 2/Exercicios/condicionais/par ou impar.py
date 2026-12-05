
#12) Faça um programa que receba um número do usuário e informe se este número é par ou ímpar.

print('BEM VINDO')

n=int(input("Digite um numero inteiro: "))

conta= n/2

if conta==1:
    print(f"{n} é par")
else:
    print(f"{n} é impar")