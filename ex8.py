import requests

url = "https://restcountries.com/v3.1/name/brazil"

response = requests.get(url)

if response.status_code == 200:
    dados = response.json()
    print("Dados recebidos:")
else:
    print(f"Erro ao acessar a API: {response.status_code}")


print(f'{dados[0]["name"]["common"]}\n{dados[0]["languages"]["por"]}\n{dados[0]["region"]}\n{dados[0]["subregion"]}\n{dados[0]["capital"][0]}\n{list(dados[0]["currencies"].keys())[0]}\n{dados[0]["currencies"]["BRL"]["symbol"]}\n{dados[0]["currencies"]["BRL"]["name"]}\n{", ".join(dados[0]["borders"])}')
