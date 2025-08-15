import requests

def obter_nome_moeda(sigla):
    nomes = {
        'USD': 'dólares americanos',
        'EUR': 'euros',
        'GBP': 'libras esterlinas',
        'JPY': 'ienes japoneses',
        'ARS': 'pesos argentinos',
        'CAD': 'dólares canadenses'
    }
    return nomes.get(sigla.upper(), 'moeda desconhecida')

def calcular_cotacao():
    sigla_moeda = input("Digite a sigla da moeda desejada (ex: USD, EUR, GBP): ").upper()
    
    url = "https://api.exchangerate-api.com/v4/latest/BRL"
    response = requests.get(url)

    data = response.json()
    taxas = data['rates']

    if sigla_moeda in taxas:
        cotacao = taxas[sigla_moeda]
        nome_moeda = obter_nome_moeda(sigla_moeda)

        print(f"\nO Real (BRL) vale {cotacao:.4f} {nome_moeda}.")
        print(f"1 BRL = {cotacao:.4f} {sigla_moeda}")

calcular_cotacao()