#operadores lógicos
#and - ambas as expressôes devem retornar verdadeiras
#or - basta apenas uma das expressões retornar verdadeira
#not - inverte o resultado da expessão lógica

idade= int(input("Digite sua idade: "))
ingresso= input("Você tem o ingresso? (s/n)")

#conjuga com operador and
if  (idade>=18 and  ingresso == "s"):
    print("seja bem vindo à festa 🥳 ")
else:
    print("Você não pode entar na festa❌")