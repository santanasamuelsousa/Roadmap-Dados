nota1 = float(input("Digite sua primeira nota no bimestre"))
nota2 = float(input("Digite a segunda nota no bimestre"))

if 0 <=  nota1 <= 10 and 0 <= nota2 <=10 :
    media = (nota1 + nota2)/2

    if media >=9:
        print(f"A, nota{media:.2f}")
    elif media >=7 and media <=8.9:
        print("B, nota{media:.2f}")
    elif media >=5 and media <= 6.9:
        print("C, nota{media:.2f}")
    else:
        print("D, nota{media:.2f}")
else:
    print(f"Nota invalida")