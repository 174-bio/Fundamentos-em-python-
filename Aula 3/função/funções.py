#definir função
def saudacao():
    print("olá")

#crie uma função com o nome que você quiser que printe qualquer coisa
#logo em seguida você deverá chamar esta função

def minhafuncao():
    print("Sou uma nova função")

def imprimenome(nome):
    print(f"Nome informado: {nome}")

def dobro(valor):
    return f"o dobro do número devolvido é {valor}"

#função com retorno
def devolveLivro(livro):
    return f"Devolução:{livro}"
#código do programa
saudacao()
minhafuncao()
imprimenome("Miguel")
dobro(10)  

qu= dobro("10")
print(qu)

