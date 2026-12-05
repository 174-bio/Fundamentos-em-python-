# Escreva um algoritimo (passo coerentes para a solção de um problema)
print("TROCA DE LAMPADA")
nome= str(input("Qual seu Nome?:"))
print(f"Olá {nome}! ")

print("procure o interruptor do comodo da casa")
print("Desliga ele!")
    
teto=input("A lamapda é no teto?: (s/n)")
if teto=="s":
    print("Procura o bocal!")
    print("pegue a escada!")
    print("coloca embaixo da lampada!")
    print("abra a escada!")
    print("Suba na escada!")
    print("desencaixe a lampada velha do  bocal!")
    print("agora rosqueie a lampada nova no bocal !")
    print("desca da escada")
    print("Guarde a escada")
    print("Ligue o interuptor")
    print("agora teste")
else:
    print("procure o bocal da lampada onde ela vai ser colocada!")
    print("desencaixe a lampada velha do  bocal!")
    print("agora rosqueie a lampada nova no bocal !")
    print("Ligue o interuptor")
    print("agora teste")

deu=str(input(f"Consegui resolver seu problema {nome}? (s/n)"))
if deu=="s":
    print(f"Fico feliz em ajudar {nome}!" )
    print("FIM")
else:
    print(f"Que pena")
    print("FIM")

