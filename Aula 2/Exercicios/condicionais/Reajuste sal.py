#8) Faça um programa que receba o nome, cargo e salário de um funcionário.
#  Se ofuncionário ganhar abaixo de 1000 reais, calcule o salário acrescido de 10%. Ao final 
# exiba o nome, o cargo e o salário desse funcionário.

print("BEM VINDO")

nome=  (input("Qual seu nome?: "))
cargo= (input("Qual seu Cargo?: "))
sal= float(input("Qual Seu salário?: "))
if sal<=1000:
    rea=sal*1.10
    print(f"""
        NOME: {nome} 
        CARGO: {cargo}
        SALARIO R${rea:.2f}
 """ )
else:
    print(f"    {nome} você não ganha reajuste de salário! ")