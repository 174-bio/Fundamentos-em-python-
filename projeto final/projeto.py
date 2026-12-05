import random
receitas= {
    "Macarronada": ["Macarrão","Molho de tomate", "Queijo"],
    "Arroz": ["Arroz", "beicon","Queijo"],
    "Sopa de legumes": ["Cenoura", "couve", "Macarrão", "bacon"],
    "Tapioca": ["Leite condesado", "Coco ralado"],
    "Omelete": ["Ovo", "Lemon peper"],
}

#função 01: sortear os pratos conforme o númeor de dias 
def sorte_card(dias):
    #random sortei sem repetir
    #list(receitas) sorteia apenas as CHAVES da "receitas"
    return random.sample(list(receitas),dias)
def salvar(cardapio):
    with open("semana.txt", "w", encoding="utf-8" ) as arquivo:
        arquivo.write("CARDAPIO DA SEMANA\n") 
        for prato in cardapio:
            arquivo.write("Prato:", {prato}, "\n")
try:
    dias_inseridos_pelo_usuario= int(input("Quantos dias vamos planejar?"))
    #usando a função sortear cardapio
    cardapio= sorte_card(dias_inseridos_pelo_usuario)

    salvar(cardapio)

except ValueError:
    print("Foi não pae, faz denovo ai fi")