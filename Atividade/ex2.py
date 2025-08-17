def caixa():

    notacem = 0
    notacinquenta= 0
    notadez = 0
    notacinco = 0
    notaum = 0

    valor =int(input("Quantos reais você deseja sacar? "))

    if valor < 10:
        print("Valor abaixo do mínimo!")
    elif valor > 600:
        print("Valor acima do máximo!")
    else:

        if valor > 99:
            notacem+= valor // 100
            valor%=100
        if valor >= 50:
            notacinquenta+= valor // 50
            valor%=50
        if valor >= 20:

            notadez+= valor // 10
            valor%=10
        if valor >= 5:
            notacinco+= valor // 5
            valor%=5
        if valor >= 1:
            notaum+= valor // 1
            valor=1

    print(f'''
          Nota(s) de R$100: {notacem}
          Nota(s) de R$50: {notacinquenta}
          Nota(s) de R$10: {notadez}
          Nota(s) de R$5: {notacinco} 
          Nota(s) de R$1: {notaum}''')
    

caixa()
    