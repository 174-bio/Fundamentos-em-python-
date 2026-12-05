#tuplas são constantes o valor nunca muda
dt_nascimento= (5,5, 2010)
print(dt_nascimento)

#desempacotar a tupla
dia, mes, ano= dt_nascimento
print(f"O pietro nasceu em: {dia}/{mes}/{ano}")

#-------------------- DICIONARIO ----------------------

dicionario = {"nome": "brenda", "idade": 25, "nota": 10}#chave, valor

alunos=[
    {"nome": "brenda", "idade": 25, "nota":   10},
    {"nome": "matheus", "idade": 15, "nota": 9.9},
    {"nome": "brenda", "idade": 26, "nota":  9.4},
    {"nome": "henrique", "idade": 29, "nota":  6}
]
    
    
#.get serve para consultar uma informação
#.items serve para mostrar todos os valores do dicionario
for chave, valor in dicionario.items():
    print(chave, "->", valor)

    for i in alunos:
        print(i["nome"],"tirou a nota:",i["nota"])
