from datetime import datetime


# Parte 1:

# salario = 1000.00
# ano_contratacao = 1995
# ano_atual = datetime.now().year

# percentual_aumento = 1.5

# for ano in range(1996, ano_atual + 1):
#     if ano == 1996:
#         salario += salario * (percentual_aumento / 100)
#     else:
#         percentual_aumento *= 2
#         salario += salario * (percentual_aumento / 100)

# print(f"Salário atual em {ano_atual}: R$ {salario:.2f}")


# Parte 2:
salario = float(input("Digite o salário inicial do funcionário (R$): "))
ano_contratacao = 1995
ano_atual = datetime.now().year

percentual_aumento = 1.5

for ano in range(1996, ano_atual + 1):
    if ano == 1996:
        salario += salario * (percentual_aumento / 100)
    else:
        percentual_aumento *= 2
        salario += salario * (percentual_aumento / 100)

print(f"Salário atual em {ano_atual}: R$ {salario:.2f}")
