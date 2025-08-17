numeros = []

while True:
    num = float(input())

    if num == -1:
        break
    numeros.append(num)

qtd_num = len(numeros)
print(f"Quantidade: {qtd_num}")

print("Valores na ordem original:", end=" ")
for num in numeros:
    print(num, end=" ")
print()
print("Valores na ordem inversa:", end=" ")
lista_invertida = numeros[::-1]
for num in lista_invertida:
    print(num, end=" ")
print()

soma = sum(numeros)
print(f"Soma: {soma}")

media = soma / qtd_num
print(f"Média: {media:.2f}")
superiores = [num for num in numeros if num > media]
print(f"Quantidade de valores acima da média: {len(superiores)}")