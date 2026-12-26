#Imprima a tabuada de um número digitado

multiplicador = int(input("Digite um numero para saber a tabuada dele: "))
multiplicando = 0

for i in range (0,10):
    resultado = multiplicador * multiplicando
    print(f"{multiplicando} x {multiplicador} = {resultado}")
    multiplicando = multiplicando + 1