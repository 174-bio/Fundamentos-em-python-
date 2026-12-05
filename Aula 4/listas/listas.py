#criar lista
frutas= ["maça","banana","abóbora","tomate","morango",]


#adicionar um item no FIM da lista!!
frutas.append("pera")


#incluir um item em QUALQUER LUGAR DA LISTA!!!
frutas.insert(3, "carambola")
print(frutas)


#excluir pelo valor item da lista
frutas.remove("banana")
print("frutas")


#excluir pela posição  dela na lista
frutas.pop(0)
print(frutas)


#colocar em ordem alfabetica

frutas.sort(key=str.lower) #sort-> prioriza as letras maiúsculas

#key=str.lower = deixa todo o texto em minúsculo
#key=str.upper deixa todo o texto em maiúscula 


#.capitalize() deixa só a primeira letra da frase em maiúscula.
#.title() deixa a primeira letra de cada palavra em maiúscula.
#.lower() deixa tudo em minúsculo. 
#.upper() deixa tudo em maiúsculo.


nome= input("Digite seu nome completo:").upper()
print(nome)
