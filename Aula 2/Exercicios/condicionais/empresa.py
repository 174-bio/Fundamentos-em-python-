
print("BEM VINDO")

sal= float(input("Digite seu salário: R$"))
if sal<500:
    nsal= sal*1.3
    print(f"Seu salário com reajuste de 30% é {nsal}")
else:
    print("Você não ganha reajuste!!")