import requests

# Solicita o nome do país ao usuário
pais = input("Digite o nome de um país (em inglês): ").strip()

# Monta a URL com o país informado
url = f"https://restcountries.com/v3.1/name/{pais}"

# Faz a requisição para a API
response = requests.get(url)

# Verifica se a requisição foi bem-sucedida
if response.status_code == 200:
    dados = response.json()
    pais_dados = dados[0]

    nome = pais_dados.get("name", {}).get("common", "Desconhecido")
    linguas = ", ".join(pais_dados.get("languages", {}).values())
    regiao = pais_dados.get("region", "Desconhecida")
    subregiao = pais_dados.get("subregion", "Desconhecida")
    capital = pais_dados.get("capital", ["Desconhecida"])[0]

    # Moeda (pega a primeira, independentemente do código)
    moedas = pais_dados.get("currencies", {})
    if moedas:
        codigo_moeda = list(moedas.keys())[0]
        moeda_info = moedas[codigo_moeda]
        simbolo_moeda = moeda_info.get("symbol", "N/A")
        nome_moeda = moeda_info.get("name", "Desconhecida")
    else:
        codigo_moeda = simbolo_moeda = nome_moeda = "Desconhecida"

    fronteiras = ", ".join(pais_dados.get("borders", ["Nenhuma"]))

    # Exibe os dados
    print("\n--- Informações do País ---")
    print(f"Nome: {nome}")
    print(f"Linguagem(ns): {linguas}")
    print(f"Região: {regiao}")
    print(f"Sub-região: {subregiao}")
    print(f"Capital: {capital}")
    print(f"Moeda: {codigo_moeda} - {nome_moeda} ({simbolo_moeda})")
    print(f"Fronteiras: {fronteiras}")

else:
    print(f"Erro ao acessar a API: {response.status_code}")
    print("Verifique se o nome do país está correto (em inglês).")
