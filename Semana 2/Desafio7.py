#calcular_desconto(valor, percentual) que devolve o valor com desconto
#Para esse exercicio vai ser descontado o valor de 6%


def desconto_vt(salario):
    desconto = salario * 0.06
    novo_salario = salario - desconto
    print(novo_salario)


salario = float(input("Digite seu salario: "))
desconto_vt(salario)
    