#14) Faça um programa receba dois valores e imprima qual é o maior número digitado.

n1= int(input("Digite um número: "))
n2= int(input("Digite outro número: "))

if n1>n2:
    print(f"{n1} é maior")
elif n1==n2:
    print(f"os numeros são iguais")

else:
    print(f"{n2} é maior")