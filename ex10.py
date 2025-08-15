import requests

cep = input("Digite o cep: ")
url = f"https://viacep.com.br/ws/{cep}/json/"

response = requests.get(url)

if response.status_code == 200:
    dados = response.json()
    print(f'bairro: {dados["bairro"]}, {dados["regiao"]} de {dados["estado"]}')

else:
    print(f'Erro ao acessar api {response.status_code}')


print(dados)