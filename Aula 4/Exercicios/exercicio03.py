#3. Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if).
lista=[3, 8, 1, 9, 4, 7]
nova=[]
for i in lista:
    if i >5:
        nova.append(i)

print(nova)

