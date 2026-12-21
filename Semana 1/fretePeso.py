
#Frete por peso: até 1 kg = R$ 10; até 5 kg = R$ 25; acima disso R$ 40 mais R$ 3 por kg extra

peso = float(input("Digite o peso, em KG: "))


if peso >0:
    if peso>5:
        txFrete= peso - 5
        txFrete = txFrete *3
        print(f"Seu frete é R$40 + a taxa de valor excdente de {txFrete}:")
    elif 1< peso <=5:
        print("Seu frete é R$25")
    else:
        print("Seu frete é R$10")
else:
    print("Digite um peso valido")
