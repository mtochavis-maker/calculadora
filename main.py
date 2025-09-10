idade = 0
ano = 2025
ano_nas = int(input("ano de nascimento: "))
idade = idade + 1
ano = ano - 1

ano_atual = int(input("ano atual: "))

if ano_nas > ano_atual:
    print("erro: ano de nascimento maior que o ano atual")
else:

    idade = ano_atual - ano_nas
    print(f"sua idade é {idade} anos. ")