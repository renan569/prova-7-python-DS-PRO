# Dados fictícios de produção anual (em toneladas)
# Estrutura: {ano: {fazenda: {cultura: produção}}}
dados = {
    2021: {
        "Fazenda A": {"milho": 120, "soja": 200, "trigo": 150},
        "Fazenda B": {"milho": 100, "soja": 180, "trigo": 130},
        "Fazenda C": {"milho": 90,  "soja": 170, "trigo": 110},
    },
    2022: {
        "Fazenda A": {"milho": 150, "soja": 210, "trigo": 160},
        "Fazenda B": {"milho": 110, "soja": 190, "trigo": 120},
        "Fazenda C": {"milho": 95,  "soja": 175, "trigo": 115},
    },
    2023: {
        "Fazenda A": {"milho": 130, "soja": 220, "trigo": 140},
        "Fazenda B": {"milho": 115, "soja": 185, "trigo": 135},
        "Fazenda C": {"milho": 100, "soja": 160, "trigo": 125},
    }
}

# --- 1) Ano com maior e menor produção total ---
totais_ano = {}
for ano, fazendas in dados.items():
    total = sum(sum(culturas.values()) for culturas in fazendas.values())
    totais_ano[ano] = total

ano_max = max(totais_ano, key=totais_ano.get)
ano_min = min(totais_ano, key=totais_ano.get)

print("=== Produção por Ano ===")
for ano, total in totais_ano.items():
    print(f"{ano}: {total} toneladas")
print(f"Ano com maior produção: {ano_max} ({totais_ano[ano_max]} toneladas)")
print(f"Ano com menor produção: {ano_min} ({totais_ano[ano_min]} toneladas)")

# --- 2) Cultura com maior e menor produção total ---
totais_cultura = {}
for ano, fazendas in dados.items():
    for culturas in fazendas.values():
        for cultura, prod in culturas.items():
            totais_cultura[cultura] = totais_cultura.get(cultura, 0) + prod

cultura_max = max(totais_cultura, key=totais_cultura.get)
cultura_min = min(totais_cultura, key=totais_cultura.get)

print("\n=== Produção por Cultura ===")
for cultura, total in totais_cultura.items():
    print(f"{cultura}: {total} toneladas")
print(f"Cultura com maior produção: {cultura_max} ({totais_cultura[cultura_max]} toneladas)")
print(f"Cultura com menor produção: {cultura_min} ({totais_cultura[cultura_min]} toneladas)")

# --- 3) Fazenda com maior e menor produção em um ano específico ---
ano_escolhido = 2022
totais_fazenda = {}
for fazenda, culturas in dados[ano_escolhido].items():
    totais_fazenda[fazenda] = sum(culturas.values())

fazenda_max = max(totais_fazenda, key=totais_fazenda.get)
fazenda_min = min(totais_fazenda, key=totais_fazenda.get)

print(f"\n=== Produção por Fazenda em {ano_escolhido} ===")
for fazenda, total in totais_fazenda.items():
    print(f"{fazenda}: {total} toneladas")
print(f"Fazenda com maior produção em {ano_escolhido}: {fazenda_max} ({totais_fazenda[fazenda_max]} toneladas)")
print(f"Fazenda com menor produção em {ano_escolhido}: {fazenda_min} ({totais_fazenda[fazenda_min]} toneladas)")
