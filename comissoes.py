import json

<<<<<<< HEAD
# Carregar vendas a partir do arquivo JSON
with open("vendas.json", "r", encoding="utf-8") as file:
    dados = json.load(file)
=======
dados = { ... seu JSON aqui ... }
>>>>>>> 6e29a21bea28e87b6dbd5d1014633e03c383f475

def calcular_comissao(valor):
    if valor < 100:
        return 0
    elif valor < 500:
        return valor * 0.01
    else:
        return valor * 0.05

comissoes = {}

for venda in dados["vendas"]:
    vendedor = venda["vendedor"]
    valor = venda["valor"]

    comissao = calcular_comissao(valor)

    if vendedor not in comissoes:
        comissoes[vendedor] = 0
    
    comissoes[vendedor] += comissao
