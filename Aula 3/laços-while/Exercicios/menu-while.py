x=2

while x!=0:
    #menu
    print("\t1) carro proprio")
    print("\t2) uber")
    print("\t3) onibus")
    print("\t4) moto")
    print('\t5) skate')
    print("\t0) sair")

    opacao= int(input("opção:"))

    if opacao==1:
        print('Você escolheu ir de carro proprio')
    elif opacao==2:
        print('Você escolheu ir de uber')
    elif opacao==3:
        print("Você escolheu ir de onibus")
    elif opacao==4:
        print("você escolheu ir de moto")
    elif opacao==5:
        print("você escolheu ir de skate")
    else:
        print("opção invalida")
        
