def media():
    nota1 = float(input())
    nota2 = float(input())
    media = (nota1 + nota2) / 2
    if media >= 9 and media <= 10:
        print('Conceito: A\nsituação: APROVADO')
    elif media >= 7.5 and media <=9:
        print("Conceito: B\nsituação: APROVADO")
    elif media >= 6 and media <=7.5:
        print('Conceito C\nsituação: APROVADO')

    elif media >= 4.0 and media <= 6.0:
        print('Conceito D\nsituação: REPROVADO')
    
    elif media < 4.0:
        print('Conceito E\nsituação: REPROVADO')


media()