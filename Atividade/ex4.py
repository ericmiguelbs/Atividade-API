gabarito = ['A', 'B', 'C', 'D', 'E', 'A', 'B', 'C', 'D', 'E']

maior_acerto = 0
menor_acerto = 10
total_alunos = 0
soma_notas = 0

while True:
    print(f"\nAluno {total_alunos + 1}")
    acertos = 0

    for i in range(10):
        resposta = input(f"Resposta da questão {i+1}: ").strip().upper()
        if resposta == gabarito[i]:
            acertos += 1

    print(f"Você acertou {acertos} questões.")

    total_alunos += 1
    soma_notas += acertos
    maior_acerto = max(maior_acerto, acertos)
    menor_acerto = min(menor_acerto, acertos)

    continuar = input("Outro aluno deseja fazer a prova? (S/N): ").strip().upper()
    if continuar != 'S':
        break

media = soma_notas / total_alunos
print("\n--- Resultados Finais ---")
print(f"Total de alunos: {total_alunos}")
print(f"Maior número de acertos: {maior_acerto}")
print(f"Menor número de acertos: {menor_acerto}")
print(f"Média da turma: {media:.2f}")