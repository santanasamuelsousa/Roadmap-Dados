print(f"""
============================================================
            Bem-vindo a calculadora de tempo
============================================================
""")

segundos = int(input("Digite o tempo em segundos para saber quantas hroas minutos e segundos"))

horas = segundos // 3600
restante = segundos % 3600
minutos = restante //60
sobra_segundos = restante % 60

print(f"Os segundos informados foram {segundos}, e convertidos em {horas} hrs, {minutos} min, {sobra_segundos} s.")

