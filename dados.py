import requests
import json

url =  'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

def buscar_restaurante():
    resposta = requests.get(url)
    if resposta.status_code != 200:
        return {"erro": f"Erro {resposta.status_code}"}

    dados_json = resposta.json()
    dados_restaurantes = {}


    for item in dados_json:
        nome_do_restaurante = item["Company"]

        if nome_do_restaurante not in dados_restaurantes:
            dados_restaurantes[nome_do_restaurante]=[]

        dados_restaurantes[nome_do_restaurante].append({
            "item": item['Item'],
            "price": item['price'],
            "description": item['description']
        })

    return dados_restaurantes    