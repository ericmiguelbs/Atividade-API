def lanchonete():
    carrinho = 0
    pedidos = []

    while True:
        print("\n--- Cardápio ---")
        print(f"{'Especificação':<20} {'Código':<10} {'Preço':>6}")
        print("-" * 40)
        print(f"{'Cachorro Quente':<20} {'100':<10} {'R$ 1,20':>6}")
        print(f"{'Bauru Simples':<20} {'101':<10} {'R$ 1,30':>6}")
        print(f"{'Bauru com ovo':<20} {'102':<10} {'R$ 1,50':>6}")
        print(f"{'Hambúrguer':<20} {'103':<10} {'R$ 1,20':>6}")
        print(f"{'Cheeseburguer':<20} {'104':<10} {'R$ 1,30':>6}")
        print(f"{'Refrigerante':<20} {'105':<10} {'R$ 1,00':>6}")


        while True:
            try:
                codigo = int(input("\nDigite o código do pedido: "))
                if codigo in [100, 101, 102, 103, 104, 105]:
                    break
                else:
                    print("Código inválido. Tente novamente.")
            except ValueError:
                print("Entrada inválida. Digite um número.")

        while True:
            try:
                quantidade = int(input("Insira a quantidade: "))
                if quantidade > 0:
                    break
                else:
                    print("Quantidade deve ser maior que zero.")
            except ValueError:
                print("Entrada inválida. Digite um número inteiro.")

        match codigo:
            case 100:
                produto = "Cachorro Quente"
                valor = 1.2
            case 101:
                produto = "Bauru Simples"
                valor = 1.3
            case 102:
                produto = "Bauru com Ovo"
                valor = 1.5
            case 103:
                produto = "Hambúrguer"
                valor = 1.2
            case 104:
                produto = "Cheeseburguer"
                valor = 1.3
            case 105:
                produto = "Refrigerante"
                valor = 1.0

        total_item = valor * quantidade
        carrinho += total_item
        pedidos.append((produto, quantidade, valor, total_item))
        print("Item adicionado com sucesso!")


        while True:
            resposta = input("\nAdicionar outro item (S/N)? ").strip().upper()
            if resposta in ['S', 'N']:
                break
            else:
                print("Resposta inválida. Digite 'S' para sim ou 'N' para não.")

        if resposta == 'N':
            break


    print("\n--- Nota Fiscal ---")
    print(f"{'Produto':<20} {'Qtd':<5} {'Unitário':<10} {'Total':<10}")
    print("-" * 50)
    for item in pedidos:
        nome, qtd, unit, total = item
        print(f"{nome:<20} {qtd:<5} R$ {unit:<8.2f} R$ {total:<8.2f}")
    print("-" * 50)
    print(f"{'Total da compra:':<35} R$ {carrinho:.2f}")
    print("Obrigado pela preferência!")


lanchonete()