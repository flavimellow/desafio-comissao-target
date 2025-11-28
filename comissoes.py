import json

# Carregar vendas a partir do arquivo JSON
with open("vendas.json", "r", encoding="utf-8") as file:
    dados = json.load(file)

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

# Exibir resultado final
print("===== COMISSÕES POR VENDEDOR =====")
for vendedor, total in comissoes.items():
    print(f"{vendedor}: R$ {total:.2f}")
