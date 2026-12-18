print("""
===================================================================================

Bem vindo ao hospital do python!
Vamos te atender de acordo com o nivel de prioridade do seu caso, para isso precisamos que você selecione uma prioridade:

===================================================================================
""")

prioridade = int(input("""Digite um numero
1 - Consulta de rotina
2 - Sintomas leves
3 - Sintomas persistentes mas ainda leves
4 - Sintomas preocupantes
5 - Acidentes emergenciais

"""))

if prioridade >= 4:
    print("Seu caso é emergencial, seu nivel é prioritario!")
else:
    print("Seu caso não é emergencial, aguarde a fila com prioridade normal!")
print("Seu atendimento foi finalizado")
