

print(" BEM VINDO ")

produto= float(input("DIGITE O VALOR DO PRODUTO: "))
porc= float(input("DIGITE O PORCENTUAL QUE VOCÊ QUER: "))

resultado=produto*(porc/100)

if porc< 50:
    print(f"você tem que vender por R${resultado+produto:.2f}")
    print(f"Você vendera por {porc}% e tera uma margem muito pequena de lucros, R${resultado:.2f} REIAS de lucro")
else:
    print(f"você tem que vender por R${resultado+produto:.2f}")
    print(f"Você tera uma margem  de R${resultado} REIAS de lucro")