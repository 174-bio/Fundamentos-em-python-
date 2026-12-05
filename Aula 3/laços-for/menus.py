
import os

#limpar a tela do python
os.system("cls" if os.name== "nt" else "clear")

#criar um menu de opções
#Escolha uma opção:
# 1) Soma
# 2) Tabuada

print("""
        |*******************************************|
        |                                           |
        |           Programas menu                  |
        |                  python                   |
        |              Versão 1.0                   |
        |                                           |
        |*******************************************| 
""")
print()
print()

#criar um menu de opções
 #Escolha uma opção:
 # 1) Soma total
 # 2) Tabuada

 #desenha menu
 #esolha do usuario
print('Escolha uma opção:')
print('\t 1) Soma total')
print("\t 2) Tabuada")
#captura a opção que o usuário digitar
opcao= int(input("Opção:"))

if opcao==1:

    x= 0

    for i in range(3):
        a= float(input(f"Digite {i+1}º número: "))

        x+=a
    print(f"A soma é {x}")

else:
    n= int(input("Digite um número para multiplicar:"))
    for i in range(1,11):
        print(f"{n}x{i}={n*i}")
        
