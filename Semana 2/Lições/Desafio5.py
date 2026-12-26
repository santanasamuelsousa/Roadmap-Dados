#Faça um programa que leia o sexo de uma pessoa,
#  mas só aceite os valores 'M' ou 'F'. Caso esteja errado, 
# peça a digitação novamente até ter um valor correto.



genero = input("Você é macho ou femea, digite M|F").upper()


while genero !="M":
    genero = input("Você digitou errado, digite novamente:").upper()
print("Fim")