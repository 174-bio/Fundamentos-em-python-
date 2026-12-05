#2. Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria".
#definir o dicionario

produto={}

nome= input("Digite o nome do produto: ").upper()
preco= float(input("Digite o preço do produto: "))
estoque=int(input("Digite a quantidade no estoque: "))

 #coloca as informações do usuario no dicionario
produto= {   "NOME": nome, 
             "preço": preco,
             "estoque": estoque
             }

#aumenta o preço em 10%
produto['preço'] = round(produto["preço"] * 1.10,2)

produto["categoria"]= input("Digite a categoria do produto: ")

#mostra o dicionario formatado mostrando só a chave dele e o seu valor
for chave, valor in produto.items():
    print(chave, "->", valor)