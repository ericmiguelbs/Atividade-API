def combustivel(tipo, litros):
    if tipo == "a":
        if qtd <= 20:
            preco = (qtd*1.90)*0.97
        else:
            preco = (qtd*1.90)*0.95
    else:
        if qtd <= 20:
            preco = (2.5*qtd)*0.96
        else:
            preco = (2.5*qtd)*0.94
    
    print(f'Valor final: {preco:.2f}')


tipo = input('''
Com qual combustivel você deseja abastecer?
A - Alcool
G - Gasolina    
''').lower()

qtd = int(input('Quantos litros deseja adicionar?'))

combustivel(tipo,qtd)