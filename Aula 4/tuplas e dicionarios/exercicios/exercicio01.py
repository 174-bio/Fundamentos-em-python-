#1. Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma. Depois tente mudar um valor e explique o erro que aparece.
#tupla da coordenada
coordenadas= (-23.6944,-46.5654)
#desempacotar
latitude, longitude= coordenadas
print(f'A latitude de São bernado do campo é {latitude} e longitude é {longitude}')

coordenadas[0]= 10 #esse codigo vai dar errado por que a tupla nunca altera seu valor
