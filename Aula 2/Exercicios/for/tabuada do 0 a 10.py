print("BEM  VINDO A TABUADA!!!")


import os

#limpar a tela do python
os.system("cls" if os.name== "nt" else "clear")

for i in range (1, 11):
    print()
    print(f"tabuada do {i} ")
    for x in range (1, 11):
        print(f"{i} x {x} = {i*x}")
