#solicite uma temperatura para o usuario. Se estiver abaixo de 16 gruas informe ao usuario pegar uma blusa . Ao final escreva fim do programa
#entrada
nome=str(input("Qual seu nome?"))
tem= float(input("Qual a temeperatura??"))

#processamento
if tem>= 30: #false

    #saida
    print(f"Ta pega, {nome}, pega um oculos de sol ai, e desce pra praia fi!!")
    
elif tem>=24:
    print(f"o tempo ta gostoso")
else:
    print(f"{nome} Coloque uma blusa por que esta frio!!!")
    