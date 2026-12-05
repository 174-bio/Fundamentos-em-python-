#1. Crie uma lista com 5 frutas. Adicione mais uma no final, remova a segunda e mostre a lista final.

frutas= ["maça","banana","abóbora","tomate","morango"]
frutas.append("pera")
frutas.pop(1)
print(*frutas, sep=", ")
