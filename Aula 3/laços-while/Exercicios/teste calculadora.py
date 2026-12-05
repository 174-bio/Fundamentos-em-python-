#limpar a tela do python
import os
os.system("cls" if os.name== "nt" else "clear")

print("""
        |*******************************************|
        |                                           |
        |           Programas caluladora            |
        |                  python                   |
        |                Versão 1.0                 |
        |                                           |
        |*******************************************| 
""")
#funções
def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

opcao=-1
print()
print()
while opcao!=0:
    #menu 
    print("\t1)somar")
    print("\t2)subtração")
    print("\t3)multiplicação")
    print("\t4)divisão")
    print("\t0)sair")
    opcao= int(input("opção: "))


    if opcao== 0:
        print("finalizando programa...")
    elif opcao== 1:
        a= float(input(f"Digite 1º número: "))
        b= float(input(f"Digite 2º número: "))
        print(f"A multiplicação é {somar(a, b)} ")
    elif opcao== 2:
        a= float(input(f"Digite 1º número: "))
        b= float(input(f"Digite 2º número: "))
        print(f"A multiplicação é {subtrair(a, b)} ")
    elif opcao== 3:
        a= float(input(f"Digite 1º número: "))
        b= float(input(f"Digite 2º número: "))
        print(f"A multiplicação é {multiplicar(a,b)} ")

    elif opcao== 4:
        a= float(input(f"Digite 1º número: "))
        b= float(input(f"Digite 2º número: "))
            
        print(f"A divisão é {dividir(a, b)} ")

