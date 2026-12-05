#3. Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone; se não existir, mostre "Contato não encontrado" (dica: use .get()).
#lista com o dicionario
agenda={}

#pergunta pro usuario
for i in range(3):
    nome= input("Digite seu nome:").upper()
    tel= str(input('Digite seu número de telefone: '))

    #coloca as informações do usuario no dicionario

    agenda[nome] = tel #relaciona o nome com o telefone
    
#testa se foi

#pergunta o nome do dono do número de telefone
achar= input("Digite o nome do dono do número de telefone: ").upper()

#procura no dicionario 
telefone= agenda.get(achar,"Contato não encontrado")

#emprimi o resultado da pesquisa
print(f"O número de telefone do {achar} é {telefone}")