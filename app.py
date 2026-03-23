# app.py

# Solicita os dados do aparelho
nome_aparelho = input("Digite o nome do aparelho (ex.: Geladeira):  ")
potencia = float(input("Digite a potência do aparelho em watts (W): "))
horas_dia = float(input("Digite o tempo médio de uso diário em horas:  "))

# Calcula o consumo mensal em kWh
consumo_mensal = (potencia * horas_dia * 30) / 1000


# Constante da tarifa (exemplo)
TARIFA = 0.75  # R$ por kWh

# Cálculo do custo estimado
custo_estimado = consumo_mensal * TARIFA

# Exibe o resultado
print(f"\nAparelho: {nome_aparelho}")
print(f"Consumo mensal aproximado: {consumo_mensal:.2f} kWh")
print(f"Custo estimado: R$ {custo_estimado:.2f}")