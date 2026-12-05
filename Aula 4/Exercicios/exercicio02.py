#2. Peça ao usuário 4 números, guarde numa lista e mostre a soma.

lista=[]
for i in range(4):
    per= float(input(f"Digite {i+1}º número:"))
    lista.append(per)
print(f"conta {sum(lista)}")
